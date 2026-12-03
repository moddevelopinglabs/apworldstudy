/* Natural AI voice for the read-aloud player.
   Runs the open-source Kokoro text-to-speech model in the browser, in a worker so
   the page stays responsive while speech is generated. The model downloads once
   from Hugging Face (about 90 MB, 8-bit) and the browser caches it, so later
   visits load it from disk and work offline.

   Messages in:  {type:'load'}  {type:'gen', id, text, voice, speed}
   Messages out: {type:'progress', file, loaded, total, status}  {type:'ready'}
                 {type:'audio', id, pcm (Float32Array), sr}  {type:'error', id, message} */
import { KokoroTTS } from 'https://cdn.jsdelivr.net/npm/kokoro-js@1.2.1/dist/kokoro.web.js';

const MODEL = 'onnx-community/Kokoro-82M-v1.0-ONNX';
let tts = null, loading = null, queue = Promise.resolve();

function load(){
  if (tts) return Promise.resolve(tts);
  if (!loading) {
    loading = KokoroTTS.from_pretrained(MODEL, {
      dtype: 'q8', device: 'wasm',
      progress_callback: p => postMessage({type: 'progress', file: p.file, loaded: p.loaded, total: p.total, status: p.status}),
    }).then(t => (tts = t)).catch(e => { loading = null; throw e; });
  }
  return loading;
}

self.onmessage = ({data}) => {
  if (data.type === 'load') {
    load().then(() => postMessage({type: 'ready'}), e => postMessage({type: 'error', message: String(e && e.message || e)}));
    return;
  }
  if (data.type === 'gen') {
    // one sentence at a time: the model session isn't built for overlapping runs
    queue = queue.then(async () => {
      try {
        const t = await load();
        const out = await t.generate(data.text, {voice: data.voice, speed: data.speed});
        const pcm = out.audio;
        postMessage({type: 'audio', id: data.id, pcm, sr: out.sampling_rate}, [pcm.buffer]);
      } catch (e) {
        postMessage({type: 'error', id: data.id, message: String(e && e.message || e)});
      }
    });
  }
};
