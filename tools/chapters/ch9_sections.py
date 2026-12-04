# Chapter 9 reading sections. Text uses **bold** and *italic*.

GROUPS = [
    ("Global context", "silver", ["s-context", "s-why-europe"]),
    ("Industrial Britain", "science", ["s-britain", "s-aristocracy", "s-middle", "s-laboring", "s-protest", "s-luddites"]),
    ("Migration", "islam", ["s-migration"]),
    ("United States and Russia", "reform", ["s-variations", "s-us", "s-russia"]),
    ("Latin America", "eastasia", ["s-latam-after", "s-latam-economy", "s-latam-europe"]),
    ("Reflections", "debate", ["s-reflections"]),
]

SECTIONS = {}
def S(id, nav, title, paras, keys, mqs):
    SECTIONS[id] = dict(nav=nav, title=title, paras=paras, keys=keys, mqs=mqs)

S("s-context", "The global context", "Industrialization: the global context", [
 "The Industrial Revolution grew out of a global problem. World population rose from about 375 million in 1400 to about 1 billion by the early 1800s, and in Western Europe, China, and Japan the main industrial fuels, **wood and charcoal**, grew scarce and expensive. Energy demand was pressing against local ecological limits. The Industrial Revolution was a twofold response: **new sources of energy** and **new technologies**.",
 "For energy, industrial societies turned to **fossil fuels** (coal, then oil and natural gas), which supplemented and largely replaced wind, water, wood, and the muscle of people and animals. Europeans also exploited **guano**, seabird droppings from islands off Peru, as a powerful fertilizer that fed growing populations. For technology, the first breakthroughs came in **British cotton textiles** in the 1700s, but the great breakthrough was the coal-fired **steam engine**, an almost limitless source of power that could drive machines, locomotives, and oceangoing ships. Industry spread to iron and steel, railroads, steamships, food processing, and construction, and a **second Industrial Revolution** later in the 1800s centered on chemicals, electricity, precision machinery, the telegraph and telephone, rubber, and printing. A \"culture of innovation\" held that things could be endlessly improved.",
 "The results were unprecedented: British industrial output grew about fiftyfold between 1750 and 1900, and industrialization spread to continental Europe and then, in the late 1800s, to the United States, Russia, and Japan. It improved material life for much of humankind but also scarred the environment. Mining altered landscapes, sewage and industrial waste poisoned rivers (London's Thames smelled so bad in 1858 that Parliament suspended its session), and coal smoke caused respiratory illness. Many scholars call the era that began with industrialization the **Anthropocene**, the \"age of man,\" when human activity started reshaping the planet's ecology and atmosphere.",
], [
 "A population boom and an energy crisis set the stage for industrialization.",
 "Fossil fuels plus new technology, above all the steam engine, transformed production.",
 "Industrialization raised living standards but began the environmental age called the Anthropocene.",
], [
 ("Continuity and change", "In what ways did the Industrial Revolution mark a sharp break with the past?", "It replaced wind, water, wood, and muscle with fossil fuels and machines, multiplied output (fiftyfold in Britain), shrank agriculture's role, and began a new environmental era. Yet it grew from older patterns such as population growth, an energy crisis, and Britain's textile trade."),
 ("Causation", "What problem did the Industrial Revolution help solve?", "A growing population was running out of wood and charcoal, the main industrial fuels. Coal and other fossil fuels, used by new technologies like the steam engine, provided vastly more energy."),
])

S("s-why-europe", "Why Europe?", "Controversies: debating \"Why Europe?\"", [
 "Why did industrialization begin in Europe? Historians have offered three broad answers. The **\"European miracle\"** view points to something special about Europe. Some stress an agricultural revolution in Britain that concentrated land and wealth, others the Scientific Revolution, though industrial technology actually came from artisans' workshops rather than scientists' laboratories. Many now speak of an eighteenth-century **\"Industrial Enlightenment\"** that joined scientific methods with a belief in progress. Others point to Europe's many small, **competing states**, whose rivalry encouraged innovation and whose need for revenue led governments to ally with merchants through charters, monopolies, and prizes.",
 "**Britain** had particular advantages: a spirit of innovation, plentiful and easily reached **coal**, a growing consumer market, cheap capital from agriculture and trade, an island that sheltered it from Europe's wars, and relatively **high wages** that pushed businesses to invent laborsaving machines.",
 "Critics call these views Eurocentric. The **\"Great Divergence\"** school notes that China, India, and the Islamic world had earlier periods of great technological creativity, and that as late as 1750 the major Eurasian societies showed rough **economic parity** in life expectancy, wages, and markets, so Europe had no obvious lead. The **\"Trade and Empire\"** school argues that Europe's empires and global trade after 1500 gave it raw materials (timber, sugar, cotton), world markets, and wealth to invest, and that demand for Asian goods like cotton cloth spurred European manufacturing. In that view industrialization was less a sign of European genius than a surprising outcome of a unique conjunction of events.",
], [
 "European miracle: something internal to Europe (culture, science, competing states) caused it.",
 "Britain had coal, capital, markets, protection from war, and high wages.",
 "Great Divergence and Trade and Empire: Europe had no early lead; empire and global trade made the difference.",
], [
 ("Argument", "Why did the Industrial Revolution begin in Britain?", "Britain had a spirit of innovation, abundant coal, a growing consumer market, cheap capital from agriculture and trade, an island position that limited war damage, and high wages that encouraged laborsaving machines; its empire and global trade also supplied raw materials and markets."),
 ("Comparison", "How do the \"European miracle\" and \"Trade and Empire\" explanations differ?", "The European miracle view finds the cause inside Europe, in its culture, science, or competing states, implying a kind of inevitability. The Trade and Empire view finds it in Europe's exploitation of the wider world, seeing industrialization as a more surprising outcome of global connections."),
])

S("s-britain", "The first industrial society", "The first industrial society", [
 "Wherever it took hold, industrialization produced an economic miracle within a century. Britain's textile industry used more than ten times as much cotton in 1850 as in 1800, coal output soared, and railroads spread across Britain and Europe like a spider web. Growth came mostly in mining, manufacturing, and services, so **agriculture**, the dominant economic sector in every earlier civilization, shrank to a small share of British income and employment.",
 "The social change was just as dramatic. One historian wrote that daily life changed more in two centuries than in the 7,000 years before. Industrialization both destroyed old ways of living and created new ones. For many it was painful and traumatic, full of conflict and insecurity, even as it eventually brought new opportunities, higher living standards, and greater participation in public life. But it did not affect every class in the same way.",
], [
 "Britain's output of cotton cloth, coal, and railroads soared.",
 "Agriculture shrank from the center of economic life.",
 "Social life changed more than in thousands of years, and each class experienced it differently.",
], [
 ("Continuity and change", "How did industrialization change Britain's economy?", "Mining, manufacturing, and services boomed while agriculture, long the dominant sector in every civilization, shrank to a small share of national income and employment."),
 ("Contextualization", "Why did the Industrial Revolution affect different groups in Britain so differently?", "It created new wealth for some, such as factory owners and professionals, while destroying older ways of life for others, such as artisans and rural laborers, so gains and losses depended on social class."),
])

S("s-aristocracy", "The aristocracy", "The British aristocracy", [
 "Individual landowning aristocrats suffered little at first. In the mid-1800s a few thousand families still owned more than half of Britain's farmland, leased to tenant farmers, and a growing urban population kept food in demand. Landowners dominated Parliament for most of the century.",
 "As a class, though, the aristocracy declined, as large landowners have in every industrial society. Urban wealth became more important, and landed nobles had to make way for businessmen, manufacturers, and bankers. By the end of the century land was no longer the basis of great wealth, and businessmen led the major political parties. The titled nobility kept its prestige and much of its wealth, and many found careers and status in the **British Empire** as administrators or settlers, which one critic called a \"system of outdoor relief for the aristocracy.\"",
], [
 "Aristocrats kept land, wealth, and prestige for a time.",
 "As a class they declined as industrial wealth became more important.",
 "The empire gave many aristocrats new roles and status.",
], [
 ("Continuity and change", "How did industrialization change the position of Britain's aristocracy?", "Aristocrats kept their titles, prestige, and much of their wealth, and still dominated Parliament for much of the century. But land stopped being the main source of great wealth, and businessmen replaced them as political leaders."),
 ("Causation", "Why was the British Empire important to the aristocracy?", "As their economic power declined at home, many aristocrats found careers, status, and wealth abroad as colonial administrators or settlers."),
])

S("s-middle", "The middle classes", "The middle classes", [
 "The **middle class** benefited most. At the top were wealthy factory and mine owners, bankers, and merchants, who assimilated into aristocratic life by buying country houses, entering Parliament, sending sons to Oxford or Cambridge, and accepting titles. Far more numerous were smaller businessmen and professionals such as doctors, lawyers, engineers, teachers, and journalists. Politically they were **liberals** who favored constitutional government, private property, free trade, and limited reform, and their pressure won the **Reform Bill of 1832**, which gave the vote to many middle-class men. Their culture prized thrift, hard work, rigid morality, \"respectability,\" and cleanliness. Samuel Smiles's *Self-Help* blamed the poor's misery on their own idleness and intemperance.",
 "Middle-class women were cast as homemakers, wives, mothers, and the moral centers of the family, creating a haven from a cutthroat world and managing \"shopping,\" a new activity. This **ideology of domesticity** assigned the home to women and paid work and public life to men. Keeping a wife out of paid work, and employing even one servant, marked middle-class status. Women's withdrawal from work proved temporary: by the late 1800s some entered teaching, clerical work, and nursing. Children's withdrawal from work into school proved lasting, since industry needed an educated workforce.",
 "A sizable **lower middle class** of clerks, salespeople, bank tellers, secretaries, telephone operators, and police officers made up about 20 percent of Britain's population by 1900. Many single women took these jobs, which set their holders apart from manual workers. The middle classes' appetite for consumer goods helped keep industrial growth going.",
], [
 "The middle class gained most; liberals won the vote for middle-class men in 1832.",
 "The ideology of domesticity confined middle-class women to the home.",
 "A growing lower middle class of service workers distinguished itself from manual labor.",
], [
 ("Continuity and change", "How did the Industrial Revolution change middle-class gender roles?", "Middle-class women were withdrawn from paid work and assigned to the home as wives, mothers, and moral guides under the ideology of domesticity, while men took paid work and public life. By the late 1800s some women entered teaching, clerical work, and nursing."),
 ("Causation", "What did the middle classes want politically?", "As liberals they wanted constitutional government, private property, free trade, and limited reform, and they won the Reform Bill of 1832, which extended the vote to many middle-class men."),
])

S("s-laboring", "The laboring classes", "The laboring classes", [
 "Some 70 percent of Britons were manual workers in mines, ports, factories, construction, workshops, and farms. They suffered most and benefited least. Their lives were shaped by rapid **urbanization**: by 1851 most Britons lived in towns and cities, and by 1900 London, with over 6 million people, was the world's largest city. Cities were overcrowded and smoky, with poor sanitation, epidemics, few public services, and polluted water. By 1850 life expectancy in England had fallen to about 39.5 years, lower than three centuries earlier. Benjamin Disraeli's novel *Sybil* described the rich and poor as \"two nations\" with no contact or sympathy.",
 "Factory work brought unwelcome new conditions. Long hours, low wages, and child labor were not new, but the monotony of machine-paced work, the factory whistle, constant supervision, rules and fines, and the boom-and-bust insecurity of capitalism were. Early textile mills favored girls and young unmarried women, who accepted lower wages. A **gendered hierarchy of labor** put men in skilled and supervisory jobs and women in low-skill jobs, and women were unwelcome in unions. Working-class women usually left outside work after marriage, since a man who could not support his wife was seen as a failure, but many still earned money at home by taking in boarders, laundry, or sewing.",
], [
 "Most Britons were manual workers who suffered most from industrialization.",
 "Rapid urbanization brought overcrowding, pollution, disease, and falling life expectancy.",
 "Factory work imposed machine discipline and a gendered hierarchy of labor.",
], [
 ("Causation", "How did industrialization harm the laboring classes?", "Rapid urbanization crowded workers into polluted, unsanitary cities where life expectancy fell, and factory work imposed long hours, low pay, monotonous machine-paced labor, strict supervision, and job insecurity."),
 ("Comparison", "How did the work lives of working-class and middle-class women differ?", "Middle-class women were kept out of paid work entirely, while many working-class girls and young women worked in mills or as servants. After marriage most working-class women left outside jobs but still earned money at home."),
])

S("s-protest", "Social protest", "Social protest and socialism", [
 "Workers responded in many ways. About a million joined **friendly societies**, self-help groups that provided sickness insurance, funerals, and social life. Some displaced artisans smashed machines. Others campaigned for the vote for working men, gradually won in the second half of the century. After **trade unions** were legalized in 1824, growing numbers of factory workers joined them to fight for better wages and conditions, alarming the upper classes at first.",
 "Socialist ideas spread. **Robert Owen**, a wealthy cotton manufacturer, built a model community at **New Lanark** in Scotland with a ten-hour day, decent housing and wages, and schooling for children. More lasting was **Karl Marx**, a German who lived in England and argued that industrial capitalism was unstable and doomed to collapse in a revolution that would create a classless **socialist** society. His ideas combined Europe's industrial, political, and scientific revolutions: industrialization created both the misery and the wealth that made socialism possible, the French Revolution showed that societies could be remade, and Marx saw his \"scientific socialism\" as discovering laws of history. Socialist parties arose across Europe. In Britain, however, the **Labour Party** founded in the 1890s favored peaceful, democratic reform, the approach known as **social democracy**, which was also strong in Germany.",
 "Marx expected society to split into a tiny rich class and a huge impoverished **proletariat**, but a large middle and lower middle class appeared, and workers' lives improved within capitalism. Unions raised wages, cheap imported food improved diets, infant mortality fell, and as working men won the vote, politicians abolished child labor, regulated factories, and began unemployment relief. Sanitary reform cleaned up cities. **Nationalism** also bound workers to their nations; in World War I, national loyalty trumped class loyalty. Still, Britain remained deeply unequal and conflicted, with about 40 percent of workers in poverty and a wave of strikes from 1910 to 1913, and it was falling behind newer industrial powers like Germany and the United States.",
], [
 "Workers organized friendly societies and trade unions and sought the vote.",
 "Owen's model community and Marx's revolutionary socialism challenged capitalism.",
 "Reform, rising living standards, and nationalism made British workers less revolutionary.",
], [
 ("Contextualization", "Why didn't Marx's predicted revolution happen in Britain?", "A large middle and lower middle class developed, workers' wages and living conditions improved through unions and reforms, workers gained the vote so politicians passed laws in their favor, and nationalism bound workers to their country."),
 ("Comparison", "How did Robert Owen's socialism differ from Karl Marx's?", "Owen sought to improve workers' lives through model industrial communities like New Lanark. Marx argued that capitalism would inevitably collapse in a revolution that would create a classless society."),
])

S("s-luddites", "The Luddites", "Zooming in: the English Luddites and machine breaking", [
 "From 1811 to 1813, bands of skilled artisans in England's woolen and cotton industries, called **Luddites** after a mythical leader named Ned Ludd, sent threats to hundreds of workshops and then smashed the new machines, burned mills, and sometimes attacked employers. The British government sent 12,000 troops to suppress them, more than it was using against Napoleon at the time, and made machine breaking a capital crime. Some sixty to seventy alleged Luddites were hanged.",
 "Elites saw Luddism as blind resistance to progress, and the word is still an insult for people who reject technology. But the movement responded to real hardship: wartime blockades hurt the textile trade, machines displaced skilled labor, harvests were poor, and elites embracing **laissez-faire** (free market) ideas had repealed old protections on wages and apprenticeships, while a 1799 law banned unions. Machine breaking was \"collective bargaining by riot.\" The Luddites looked back to an older moral economy of craft pride and paternal responsibility, but they also anticipated the future with demands for a minimum wage, an end to child labor, and the right to organize. The movement faded after 1813, a reminder that progress claims victims as well as beneficiaries.",
], [
 "Luddites smashed machines that threatened skilled jobs.",
 "Harsh repression followed, including the death penalty for machine breaking.",
 "Their protest reflected real hardship and anticipated later labor demands.",
], [
 ("Causation", "What led to the Luddite uprising?", "Machines were replacing skilled artisans, wartime blockades and poor harvests caused unemployment and hunger, laissez-faire policies had removed old protections for workers, and unions were illegal, leaving few other ways to protest."),
 ("Continuity and change", "In what ways did the Luddites look backward and in what ways forward?", "They looked back to an older way of life with craft pride and paternal responsibility from employers and government, but looked forward with demands for a minimum wage, an end to child labor, and the right to form unions."),
])

S("s-migration", "Europeans in motion", "Europeans in motion", [
 "Industrialization set millions of Europeans in motion. Within Europe, half or more of the population moved from countryside to city by the mid-1800s. More significant for world history, between 1815 and 1939 some 50 to 55 million people, about 20 percent of Europe's population, emigrated to the Americas, Australia, New Zealand, South Africa, and elsewhere. **Push factors** included poverty, population growth, and the decline of peasant farming and artisan work; **pull factors** included demand for labor, available land, and cheap travel by railroad and steamship. Perhaps 7 million later returned.",
 "The effects were global. Overseas Europeans and their descendants grew from under 1 percent of the world's population in 1800 to 11 percent by 1930. **Australia and New Zealand** became settler colonies that overwhelmed native peoples such as the Maori through conquest, land seizure, and disease. Smaller settler communities in South Africa, Kenya, Rhodesia, and Algeria created sharp racial divides. Latin America received about 20 percent of the migrants, mostly Italians, Spaniards, and Portuguese, the great majority going to Argentina and Brazil, where as \"whites\" they gained advantages over mixed-race, Native, and African populations.",
 "The **United States** received the most, about 32 million from all over Europe, and offered land and industrial jobs. It turned immigration into a national myth, the **melting pot**, though earlier Protestant immigrants scorned later Catholic and Jewish arrivals from Southern and Eastern Europe as \"un-American.\" Immigration fueled westward expansion and the displacement of Native Americans. In Russia, after the serfs were freed in 1861, some 13 million Russians and Ukrainians moved to **Siberia** and millions more to Central Asia, helped by the Trans-Siberian Railroad and encouraged by the government.",
], [
 "Some 50 to 55 million Europeans emigrated, pushed by poverty and pulled by land and jobs.",
 "Settler colonies in Australia and New Zealand overwhelmed native peoples.",
 "The U.S. took the most immigrants; Russians settled Siberia and Central Asia.",
], [
 ("Causation", "What pushed and pulled Europeans to migrate in the industrial age?", "They were pushed by poverty, rapid population growth, and the displacement of peasant farming and artisan work, and pulled by demand for labor, available land, and cheap transportation by railroad and steamship."),
 ("Comparison", "How did the immigrant experience in the United States differ from that in Latin America?", "The United States received far more and more diverse immigrants, offered both land and industrial jobs, and made immigration a national myth of the melting pot; in Latin America, immigrants were fewer, mostly Southern European, and jobs and land were scarcer."),
])

S("s-variations", "Variations on a theme", "Variations on a theme", [
 "Industrialization soon spread beyond Britain, to continental Europe and by the late 1800s to the United States, Russia, and Japan. Everywhere it had similar results: huge increases in production, rapid urbanization, the decline of aristocrats, artisans, and peasants, the growth of the middle class and a factory working class, middle-class women leaving paid work, lower pay for working women, and trade unions and socialist movements that brought new social conflict.",
 "But each country's history shaped its version. France industrialized more slowly and less disruptively than Britain. Germany began with **heavy industry** (iron, steel, and coal) rather than textiles, concentrated production in huge companies called **cartels**, and produced a more militant, Marxist labor movement. The sharpest contrast was between the two giants on Europe's edges: the democratic United States and autocratic Russia.",
], [
 "Industrialization brought similar social changes wherever it spread.",
 "Each country's version differed in pace, industries, and the role of the state.",
 "Germany began with heavy industry and large cartels.",
], [
 ("Comparison", "What was common to industrialization everywhere?", "Rising production, rapid urbanization, the decline of aristocrats, artisans, and peasants, growth of a middle class and factory working class, women's withdrawal from paid work or lower pay, and new unions and socialist movements."),
 ("Comparison", "How did German industrialization differ from Britain's?", "Germany began with heavy industry rather than textiles, concentrated production in large cartels, and developed a more militant, Marxist-oriented labor movement."),
])

S("s-us", "The United States", "The United States: industrialization without socialism", [
 "American industrialization began in New England textile factories in the 1820s and exploded after the **Civil War**. Its huge size, natural resources, growing domestic market, and political stability made the United States the world's leading industrial power by 1914, producing more than a third of the world's manufactured goods. About a third of its investment came from European capitalists, but unlike Latin America it used that money to build an independent industrial economy. The government helped indirectly through tax breaks, huge **land grants to railroads**, easy incorporation laws, and little regulation, fostering giant firms like U.S. Steel.",
 "Americans pioneered **mass production**, with interchangeable parts, the assembly line, and \"scientific management,\" along with a middle-class **culture of consumption** built on advertising, mail-order catalogs, and department stores. Henry Ford vowed to \"democratize the automobile\" with the Model T, and self-made industrialists like Ford, Andrew Carnegie, and John D. Rockefeller became heroes. Yet a widening gap separated rich and poor: steelworkers at Carnegie's Homestead plant worked twelve-hour days nearly every day of the year, and immigrants crowded into New York tenements. Labor protest, strikes, and violence followed, as in the 1877 railroad strike put down by militias and federal troops.",
 "Unlike Europe, the United States produced **no major working-class or socialist party**; the Socialist Party's best showing was 6 percent of the presidential vote in 1912. The reasons: conservative unions like the **American Federation of Labor**, which organized skilled workers and avoided party politics; a workforce divided by ethnicity, religion, and race; a higher standard of living, with cheaper land and more home ownership; and a large white-collar workforce with middle-class hopes. Challenges came instead from **Populists**, farmers who attacked banks, monopolies, and both parties, and from **Progressives**, who won wages-and-hours laws, sanitation standards, and antitrust laws. Socialism came to be seen as \"un-American.\"",
], [
 "The U.S. became the leading industrial power by 1914, helped by size, resources, and markets.",
 "Mass production and a culture of consumption made industrialists into heroes.",
 "Divided workers, conservative unions, and higher living standards kept socialism weak.",
], [
 ("Contextualization", "Why was socialism weak in the United States?", "Conservative unions like the AFL focused on skilled workers and avoided politics, the workforce was divided by ethnicity, religion, and race, workers enjoyed a higher standard of living with cheaper land and more home ownership, and many held white-collar jobs with middle-class hopes."),
 ("Causation", "What factors made the United States the leading industrial power by 1914?", "Its huge size, abundant natural resources, large domestic market, political stability, European investment, and government support such as railroad land grants and easy incorporation laws."),
])

S("s-russia", "Russia", "Russia: industrialization and revolution", [
 "Russia was the opposite of the United States: an **absolute monarchy** with no parliament, legal parties, or national elections until 1905, ruled by a tsar answerable to God alone, with a westernized nobility and, until 1861, a mass of peasant serfs. In the United States change bubbled up from society; in Russia it came **from above**, as the state tried to catch up with Europe. After defeat in the **Crimean War** (1854 to 1856) showed Russia's weakness, the tsar freed the serfs in 1861, and from the 1860s the state directed industrial development far more than in Western Europe or the United States.",
 "By the 1890s Russia's industrial takeoff was under way, focused on **railroads and heavy industry** and financed largely by foreign investment. By 1900 Russia ranked fourth in the world in steel. Industry was concentrated in a few cities, such as Moscow and St. Petersburg, in very large factories. A new middle class wanted a political voice but depended on the state. Factory workers, only about 5 percent of the population, quickly became radical because of harsh conditions, crowded housing, thirteen-hour days, and no legal outlet for grievances, so they turned to large strikes. Marxist intellectuals founded the illegal **Russian Social Democratic Labor Party** in 1898.",
 "After Russia's defeat by **Japan**, the **Revolution of 1905** broke out: workers struck and formed councils called **soviets**, and peasants, students, non-Russian nationalities, and soldiers and sailors rebelled. The tsar granted a constitution, legalized unions and parties, and allowed an elected assembly, the **Duma**, but reluctantly and often only on paper. Strikes surged again in 1914. The hardships of World War I, added to the tensions of industrialization under autocracy, led to the **Russian Revolution of 1917**, which brought **Lenin** and the radical **Bolsheviks** to power and created the world's first socialist society. Only in Russia did industrialization lead to violent revolution.",
], [
 "Change in Russia came from the state, which freed the serfs and directed industrialization.",
 "Harsh conditions and no legal outlet radicalized Russia's small working class.",
 "The 1905 revolution forced limited reforms; 1917 brought the Bolsheviks to power.",
], [
 ("Comparison", "How did industrialization in Russia differ from industrialization in the United States?", "Russia's was directed by an autocratic state trying to catch up with Europe and relied heavily on foreign investment, while change in the democratic United States came from private enterprise; Russia's workers, with no legal outlet, became revolutionary, while American workers did not embrace socialism."),
 ("Causation", "What created a revolutionary situation in Russia by the early 1900s?", "Rapid state-led industrialization produced a small but radical working class with harsh conditions and no legal unions or parties, a middle class denied a political voice, and an autocracy that resisted reform. Defeat by Japan sparked the 1905 revolution, and World War I's hardships brought the 1917 revolution."),
])

S("s-latam-after", "After independence", "After independence in Latin America", [
 "Outside Europe and North America, only Japan industrialized in the 1800s. Elsewhere there were small experiments, but the main effect of industrialization was felt from outside, as in **Latin America**. Independence had been long and destructive, leaving populations reduced, mines flooded, farms abandoned, and treasuries empty. Spanish America's four viceroyalties broke into eighteen countries, and wars followed: Mexico lost huge territories to the United States, and Paraguay was devastated by a war with Argentina, Brazil, and Uruguay.",
 "Politics was unstable. **Conservatives** wanted centralized authority, the old colonial social order, and an alliance with the Catholic Church, which owned perhaps half of all productive land. Their rivals, the **Latin American liberals**, attacked the Church, sought modest reforms, and preferred federalism. These conflicts let military strongmen called **caudillos** take power as defenders of order. Mexico's Antonio López de Santa Anna was president at least nine separate times, and constitutions came and went quickly.",
 "Society changed little. Women remained outside politics. Slavery ended in most countries by midcentury but lasted in Brazil and Cuba until the late 1880s. Legal racial categories largely disappeared, but businesses, ranches, and **haciendas** (plantations) stayed in the hands of **creole** white men oriented toward Europe. A few mestizo men rose through the military; most Black, Native, and mixed-race people stayed poor. Open rebellion was rare, with exceptions such as the **Caste War of Yucatán**, a long Maya struggle to drive out European and mestizo intruders.",
], [
 "Independence left Latin America devastated and divided into many states.",
 "Conservatives and liberals clashed, and caudillos seized power.",
 "Colonial social hierarchies largely survived; creole elites kept control.",
], [
 ("Continuity and change", "What changed and what stayed the same in Latin American society after independence?", "Legal racial categories largely disappeared and slavery ended in most places, but creole elites kept control of land and business, women stayed excluded from politics, and most Black, Native, and mixed-race people remained poor."),
 ("Causation", "Why did caudillos come to power in many Latin American countries?", "Bitter, often violent conflicts between conservatives and liberals created instability, and military strongmen took power claiming to defend order and property."),
])

S("s-latam-economy", "Facing the world economy", "Facing the world economy", [
 "In the second half of the 1800s, countries like Mexico, Peru, and Argentina grew more stable, and Latin America became tied more closely to a world economy driven by European and North American industry. Steamships and the underwater **telegraph** shrank the distance. The result was a Latin American **export boom**: after 1850, the value of goods sold abroad grew roughly tenfold.",
 "Latin America sold the raw materials and food the industrial world needed: silver from Mexico, **copper** from Chile for the electrical industry, **tin** from Bolivia for cans, **nitrates** from Chile and **guano** from Peru for fertilizer, **wild rubber** from the Amazon for tires, sisal from Mexico for harvester twine, bananas from Central America, beef from Argentina, cacao from Ecuador, **coffee** from Brazil and Guatemala, and sugar from Cuba. In return it imported textiles, machinery, tools, weapons, and luxury goods.",
 "Large amounts of **foreign investment** followed, mostly from Britain, which invested more in Argentina than in its colony of India, along with France, Germany, Italy, and the United States. By 1910 U.S. businesses controlled 40 percent of Mexican property. Much of the money built **railroads** that carried exports to the coast; Mexico's rail network grew from a few hundred miles to 15,000, and Argentina had more track per person than the United States.",
], [
 "Steamships and telegraphs tied Latin America to the industrial world economy.",
 "An export boom sold raw materials and food for manufactured imports.",
 "Foreign investment, especially British, built railroads aimed at exporting.",
], [
 ("Causation", "What processes tied Latin America more closely to the global economy?", "Political stability in some countries, steamships and the telegraph, industrial countries' demand for food and raw materials, foreign investment, and railroads built to carry exports to the coast."),
 ("Comparison", "How did Latin America's role in the world economy differ from that of industrializing countries?", "Latin America exported raw materials and food such as copper, tin, rubber, coffee, and beef, and imported manufactured goods, while industrializing countries did the reverse."),
])

S("s-latam-europe", "Becoming like Europe?", "Becoming like Europe?", [
 "To Latin American elites this all looked like progress. Economies grew, the population more than doubled thanks to public health measures, and cities modernized with streetcars, telephones, and movies. **Buenos Aires** called itself the \"Paris of South America.\" To become more European, countries recruited European immigrants to \"whiten\" their populations; Argentina received some 2.5 million, mostly from Spain and Italy.",
 "But few benefited. Landowners gained as exports and land values rose, and a small urban middle class grew, but in Mexico in the 1890s the upper class was about 1 percent and the middle class perhaps 8 percent; everyone else was lower class and mostly poor. A small urban working class formed unions and struck, and authoritarian governments crushed them: Mexico's dictator **Porfirio Díaz** invited Arizona Rangers to put down a strike at Cananea, and Chilean police killed more than 1,000 protesting nitrate miners and their families at Iquique. In the countryside, attacks on communal land and debt pushed peasants off their land or into dependent labor on haciendas.",
 "Only in Mexico did inequality explode into national revolution. The **Mexican Revolution** (1910 to 1920) united middle-class reformers, workers, and peasants against Díaz and cost about a million lives. Peasant armies under **Pancho Villa** and **Emiliano Zapata** seized haciendas but never held national power. The **Constitution of 1917** promised universal male suffrage, land redistribution, limits on the Church and on foreign ownership, and workers' rights such as a minimum wage and an eight-hour day. Most important, the export boom never sparked an Industrial Revolution: the poor majority was too small a market, landowners profited from exports, and leaders favored **free trade** over protective tariffs. The result was **dependent development**, growth financed from abroad and dependent on foreign decisions, which critics called a new colonialism. Brazil's rubber boom collapsed when rubber seeds were taken to start plantations in Malaysia, the U.S.-owned **United Fruit Company** dominated Central America's \"banana republics,\" and the United States intervened militarily in Cuba, Haiti, the Dominican Republic, Nicaragua, and Mexico.",
], [
 "Elites modernized cities and recruited Europeans, but most people stayed poor.",
 "The Mexican Revolution redistributed land and expanded rights through the 1917 constitution.",
 "The export boom produced dependent development, not industrialization.",
], [
 ("Causation", "Why didn't the export boom lead to an Industrial Revolution in Latin America?", "A mostly impoverished population offered a small market for manufactured goods, landowners profited from exports and had little reason to invest in industry, and leaders embraced free trade and relied on import taxes instead of protecting new industries with tariffs."),
 ("Comparison", "How did the Mexican Revolution compare with the later Russian Revolution?", "Both drew on peasants and workers against an authoritarian regime, but in Mexico the most radical leaders, Villa and Zapata, never took lasting national power, while in Russia the radical Bolsheviks seized the state; Mexico's revolution also had much less international influence."),
])

S("s-reflections", "History and horse races", "Reflections: history and horse races", [
 "Historians are fascinated by \"firsts,\" such as the first agriculture or the first printing press, because they represent something new and often brought power to their creators. But focusing on firsts can create a winners-and-losers view of history, like a horse race toward a finish line, when most firsts were unplanned results of converging circumstances.",
 "The Industrial Revolution is an example. In the 1800s many Europeans saw their machines as proof of cultural and racial superiority, and historians have sometimes looked for a special European genius. World historians stress instead that Britain's breakthrough was not a deliberate race but a surprising outcome of countless individual decisions in a global context, though later societies did deliberately try to catch up. Just as no one thinks of agriculture as a Middle Eastern invention today, industrialization may come to be seen as a global process rather than a European one.",
], [
 "Focusing on \"firsts\" can turn history into a misleading race.",
 "Britain's industrial breakthrough was unplanned; later industrializers raced to catch up.",
 "Industrialization may come to be seen as global rather than European.",
], [
 ("Argument", "Was the Industrial Revolution a sign of European superiority?", "No. World historians see Britain's breakthrough as an unexpected outcome of many decisions within a global context, including trade and empire, rather than proof of European genius; Europeans used machines to claim superiority, but other societies soon industrialized too."),
 ("Contextualization", "Why might future historians focus less on where industrialization began?", "Because it spread across the world, its global pattern and its social and environmental consequences may matter more than its European origins, just as agriculture is no longer seen as Middle Eastern."),
])
