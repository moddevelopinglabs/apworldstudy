/* Natural AI voice for the read-aloud player.
   Runs the open-source Kokoro text-to-speech model in the browser, in a worker so
   the page stays responsive while speech is generated. The model downloads once
   from Hugging Face and the browser caches it, so later visits load it from disk
   and work offline. Two versions:
     gpu: full precision on the graphics card (WebGPU), about 310 MB, about 3x
          faster than real time on a recent laptop
     cpu: 8-bit on the processor (WebAssembly), about 90 MB, roughly real time
          when the page is cross-origin isolated (several threads), half that if not
   (The half-precision GPU model is smaller but its audio measured noticeably
   different from the full model, so it isn't used.)

   Messages in:  {type:'load', model:'gpu'|'cpu'}  {type:'gen', id, text, voice, speed}
   Messages out: {type:'progress', file, loaded, total, status}  {type:'ready', model}
                 {type:'audio', id, pcm (Float32Array), sr}  {type:'error', id, message} */
import { KokoroTTS } from 'https://cdn.jsdelivr.net/npm/kokoro-js@1.2.1/dist/kokoro.web.js';

const MODEL = 'onnx-community/Kokoro-82M-v1.0-ONNX';
const CONFIG = { gpu: {dtype: 'fp32', device: 'webgpu'}, cpu: {dtype: 'q8', device: 'wasm'} };
let tts = null, loading = null, queue = Promise.resolve();

function load(model){
  if (tts) return Promise.resolve(tts);
  if (!loading) {
    loading = KokoroTTS.from_pretrained(MODEL, {
      ...CONFIG[model === 'gpu' ? 'gpu' : 'cpu'],
      progress_callback: p => postMessage({type: 'progress', file: p.file, loaded: p.loaded, total: p.total, status: p.status}),
    }).then(t => (tts = t)).catch(e => { loading = null; throw e; });
  }
  return loading;
}

self.onmessage = ({data}) => {
  if (data.type === 'load') {
    load(data.model).then(() => postMessage({type: 'ready', model: data.model}), e => postMessage({type: 'error', message: String(e && e.message || e)}));
    return;
  }
  if (data.type === 'gen') {
    // one piece at a time: the model session isn't built for overlapping runs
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
