# Chapter 9 quiz bank, topics, key terms, and matching sets.
# Rules (see memory: quiz preferences): no questions whose answer is a year or
# a number; all four choices share a shape and similar length.

TOPICS = [
 ["Industrialization: the global context", "Global context", "s-context"],
 ["Debating Why Europe?", "Why Europe?", "s-why-europe"],
 ["The first industrial society", "First industrial society", "s-britain"],
 ["The British aristocracy", "Aristocracy", "s-aristocracy"],
 ["The middle classes", "Middle classes", "s-middle"],
 ["The laboring classes", "Laboring classes", "s-laboring"],
 ["Social protest and socialism", "Protest and socialism", "s-protest"],
 ["The Luddites", "Luddites", "s-luddites"],
 ["Europeans in motion", "Migration", "s-migration"],
 ["Variations on a theme", "Variations", "s-variations"],
 ["The United States", "United States", "s-us"],
 ["Russia", "Russia", "s-russia"],
 ["After independence in Latin America", "Latin America after independence", "s-latam-after"],
 ["Facing the world economy", "Export boom", "s-latam-economy"],
 ["Becoming like Europe?", "Becoming like Europe?", "s-latam-europe"],
 ["History and horse races", "Horse races", "s-reflections"],
]
CTX, WHY, BR, ARI, MID, LAB, PRO, LUD, MIG, VAR, US, RU, LAA, LAE, LAB2, REF = [t[0] for t in TOPICS]

QUIZ = []
def mc(sec, q, answer, wrong, hint):
    assert len(wrong) == 3
    QUIZ.append({"section": sec, "q": q, "answer": answer, "accepted": [answer], "hint": hint, "type": "mc", "wrong": wrong})
def typed(sec, q, answer, accepted, hint, kind="contains"):
    QUIZ.append({"section": sec, "q": q, "answer": answer, "accepted": [answer] + [a for a in accepted if a != answer], "hint": hint, "type": kind})

# --- Global context
mc(CTX, "What problem pressed on Western Europe, China, and Japan before industrialization?", "A shortage of wood and charcoal for fuel", ["A collapse in the population of farmers", "A shortage of silver for paying taxes", "A surplus of coal that no one could use"], "The main industrial fuels grew scarce.")
mc(CTX, "The Industrial Revolution combined which two developments?", "New energy sources and new technologies", ["New religions and new trade routes", "New overseas empires and new colonial armies", "New crops and new farming villages"], "A twofold revolution.")
mc(CTX, "Which energy source did the Industrial Revolution come to rely on?", "Fossil fuels such as coal", ["Wind and water mills", "Wood and charcoal", "Human and animal muscle"], "Coal, oil, and natural gas.")
typed(CTX, "What seabird droppings from islands off Peru were used as fertilizer?", "Guano", [], "Starts with G.", "exact")
mc(CTX, "Which industry saw the earliest industrial innovations in eighteenth-century Britain?", "Cotton textiles", ["Silver mining", "Shipbuilding", "Sugar refining"], "Spinning and weaving.")
typed(CTX, "What coal-fired invention was the great breakthrough of the Industrial Revolution?", "Steam engine", ["The steam engine", "Steam engines"], "It used steam to drive machines.")
mc(CTX, "What did the second Industrial Revolution focus on?", "Chemicals, electricity, and precision machinery", ["Cotton spinning, coal mining, and canals", "Silver, spices, and the slave trade", "Windmills, water wheels, and wooden sailing ships"], "Later in the 1800s.")
mc(CTX, "What belief sustained the explosion of technological innovation?", "A culture of innovation", ["A culture of tradition", "A fear of machines", "A ban on patents"], "Things could always be improved.")
mc(CTX, "Which was an environmental effect of the Industrial Revolution?", "Polluted rivers and smoky, unhealthy air", ["Cleaner cities and healthier air", "Regrowth of European forests", "An end to the use of fossil fuels in Europe"], "London's Thames.")
typed(CTX, "What name, meaning \"age of man,\" do many scientists give the era of human-caused planetary change?", "Anthropocene", ["The Anthropocene"], "From the Greek for human.", "exact")

# --- Why Europe
mc(WHY, "Which explanation argues that something unique within Europe caused industrialization?", "The European miracle", ["The Great Divergence", "Trade and empire", "Dependent development"], "Miraculous features of European history.")
mc(WHY, "Where did most early industrial technologies actually come from?", "Artisans' and craftsmen's workshops", ["Scientists' university laboratories", "Government research academies", "Church monasteries and schools"], "Not the laboratory.")
typed(WHY, "What eighteenth-century cultural pattern mixed scientific methods with a belief in progress?", "Industrial Enlightenment", ["The Industrial Enlightenment"], "Industry + a Chapter 7 movement.")
mc(WHY, "How might Europe's many competing states have encouraged innovation?", "Rivalry pushed governments to ally with merchants", ["Rivalry ended all trade between states", "Rivalry made every state adopt free trade", "Rivalry kept merchants under strict royal control"], "States needed revenue.")
mc(WHY, "Which was an advantage Britain had for industrialization?", "Plentiful, easily accessible coal", ["The largest population in all of Europe", "A shortage of skilled workers", "Very low wages for factory labor"], "Fuel for steam engines.")
mc(WHY, "Why did Britain's relatively high wages encourage industrialization?", "They rewarded inventing laborsaving machines", ["They let workers buy factories of their own", "They made British goods cheaper than India's", "They attracted engineers from China and Japan"], "Machines replace costly labor.")
mc(WHY, "What does the Great Divergence school argue about Eurasia in the mid-eighteenth century?", "Its major societies were roughly equal economically", ["Europe was already far richer than Asia", "China had already industrialized", "India was already the world's leading industrial power"], "A world of surprising resemblances.")
mc(WHY, "According to the Trade and Empire school, what fueled European industrialization?", "Resources and markets gained through empire", ["Europe's unique culture of freedom", "A sudden rise in European wages", "Scientific discoveries made in European universities"], "Raw materials and markets of the planet.")
mc(WHY, "Which Asian product's popularity spurred European manufacturers to make their own version?", "Cotton cloth", ["Silver coins", "Wild rubber", "Fur pelts"], "From India.")

# --- First industrial society
mc(BR, "Which country was the world's first industrial society?", "Great Britain", ["France", "Germany", "The United States"], "Where it began.")
mc(BR, "What happened to agriculture's role in Britain's economy?", "It shrank to a small share of income and jobs", ["It grew to employ most of the population", "It stayed the largest source of national income", "It was abolished in favor of imported food"], "Mining, manufacturing, and services boomed.")
mc(BR, "How did historian Eric Hobsbawm describe industrialization's effect on British society?", "It destroyed old ways of life without saying how to build new ones", ["It preserved the old ways of life and simply added new kinds of machines", "It changed the lives of the rich but left the poor untouched", "It brought immediate prosperity to every social class"], "Destroyed and created.")

# --- Aristocracy
mc(ARI, "What happened to the British aristocracy as a class during industrialization?", "It declined as urban wealth grew more important", ["It grew richer and took over most of the new factories", "It was abolished by an act of Parliament", "It moved to the colonies all at once"], "Make way for businessmen.")
mc(ARI, "Where did many British aristocrats find new careers and status?", "In the British Empire", ["In the trade unions", "In the textile mills", "In the Labour Party"], "Outdoor relief for the aristocracy.")

# --- Middle classes
mc(MID, "Which group benefited most conspicuously from industrialization?", "The middle class", ["The aristocracy", "The laboring classes", "The rural peasantry"], "Factory owners, bankers, professionals.")
mc(MID, "How did the wealthiest businessmen relate to the aristocracy?", "They assimilated into aristocratic life", ["They abolished aristocratic titles", "They refused to mix with aristocrats", "They joined the working-class unions"], "Country houses and titles.")
mc(MID, "What were the political views of most middle-class Britons?", "Liberal: constitutional government and free trade", ["Socialist: public ownership of all factories and land", "Conservative: rule by the landed aristocracy", "Monarchist: absolute power for the king"], "Reform within limits.")
typed(MID, "What 1832 law gave the vote to many middle-class British men?", "Reform Bill", ["Reform Bill of 1832", "Reform Act", "The Reform Bill"], "It reformed voting.")
typed(MID, "Which author's book Self-Help said hard work separated the middle class from the poor?", "Samuel Smiles", ["Smiles"], "His surname is a happy face.")
mc(MID, "Which values characterized middle-class culture?", "Thrift, hard work, and respectability", ["Leisure, luxury, and aristocratic display", "Class struggle and revolutionary action", "Rejection of all private property"], "Self-Help.")
typed(MID, "What ideology defined the home as the proper sphere for middle-class women?", "Ideology of domesticity", ["Domesticity", "The ideology of domesticity", "Cult of domesticity"], "From the Latin for home.")
mc(MID, "What marked a middle-class family's status?", "A wife who did not work for pay", ["A wife who ran a factory", "Children who worked in mills", "A husband who farmed his own land"], "She was a lady.")
mc(MID, "Which change proved more lasting than women's withdrawal from work?", "Children's withdrawal into schools", ["Men's withdrawal from factory work", "Families' return to rural farms", "Servants' withdrawal from households"], "Industry needed educated workers.")
mc(MID, "Which jobs made up the growing lower middle class?", "Clerks, salespeople, and secretaries", ["Miners, dockworkers, and farm laborers", "Landowners, nobles, and bishops", "Peasants, serfs, and herders"], "Service-sector work.")

# --- Laboring classes
mc(LAB, "Who suffered most and benefited least from British industrialization?", "The laboring classes", ["The middle classes", "The aristocracy", "The lower middle class"], "Manual workers.")
mc(LAB, "What shaped the lives of British workers above all?", "Rapid urbanization", ["Rural emigration", "Religious revival", "Colonial service"], "Moving to cities.")
mc(LAB, "What were early industrial cities like?", "Overcrowded, smoky, and unsanitary", ["Spacious, clean, and well planned", "Small, rural, and mostly empty", "Walled, quiet, and self-sufficient"], "Few public services.")
typed(LAB, "Which author's novel Sybil called the rich and poor \"two nations\"?", "Benjamin Disraeli", ["Disraeli"], "A future prime minister.")
mc(LAB, "What was new and unwelcome about factory work?", "Machine-paced work and constant watching", ["Long hours and very low wages", "The use of child labor", "Working for someone else"], "The factory whistle.")
mc(LAB, "Whom did early British textile mills prefer to hire?", "Young unmarried women", ["Older skilled craftsmen", "Retired soldiers", "Aristocratic landowners"], "They accepted lower wages.")
typed(LAB, "What term describes men holding skilled jobs and women holding low-skill jobs in factories?", "Gendered hierarchy of labor", ["Gendered hierarchy", "Gender hierarchy of labor"], "Hierarchy by gender.")
mc(LAB, "What did most working-class women do after marriage?", "Left outside work but earned money at home", ["Became factory supervisors", "Joined trade unions in very large numbers", "Moved back to the countryside"], "Boarders, laundry, sewing.")

# --- Protest and socialism
typed(PRO, "What were working-class self-help groups that offered insurance and funerals called?", "Friendly societies", ["Friendly society"], "Sounds welcoming.")
mc(PRO, "What did British workers gain the legal right to form in the 1820s?", "Trade unions", ["Political parties", "Soviets", "Cartels"], "To bargain for wages.")
typed(PRO, "Which British cotton manufacturer built a model industrial community at New Lanark?", "Robert Owen", ["Owen"], "First name Robert.")
typed(PRO, "Who argued that capitalism would collapse in a revolution creating a classless society?", "Karl Marx", ["Marx"], "German-born, lived in England.")
mc(PRO, "Why did Marx call his ideas \"scientific socialism\"?", "He believed he had found laws of historical change", ["He wanted scientists to run the government", "He thought factories should only make lab equipment", "He based them on Darwin's experiments with plants"], "Like Newton's laws.")
typed(PRO, "What working-class party, founded in Britain in the 1890s, favored peaceful reform?", "Labour Party", ["Labor Party", "The Labour Party", "Labour"], "Named for work.")
typed(PRO, "What approach to socialism favored a peaceful, democratic transition?", "Social democracy", ["Social democrats", "Social democratic"], "Social + rule by the people.")
mc(PRO, "Which development Marx did not foresee helped reduce revolutionary feeling?", "A large middle and lower middle class", ["A tiny class of very rich owners", "A huge and increasingly impoverished working class", "Frequent crises of overproduction"], "Between owners and workers.")
mc(PRO, "Which helped improve British workers' lives within capitalism?", "Unions, cheap food, and reform laws", ["Revolution, war, and the confiscation of property", "Emigration of all factory owners", "A ban on all machinery"], "Capitalism could reform.")
mc(PRO, "How did nationalism affect working-class radicalism?", "It bound workers to their nation over their class", ["It united workers of all nations against their employers", "It turned British workers toward revolution", "It had no effect on workers' loyalties"], "World War I.")
mc(PRO, "How was Britain doing economically by the early twentieth century?", "Falling behind newer industrial powers", ["Leading the world by a widening margin", "Returning to an agricultural economy", "Becoming a colony of the United States"], "Germany and the United States.")

# --- Luddites
mc(LUD, "Who were the Luddites?", "Artisans who smashed new machines", ["Owners who built the first factories", "Farmers who invented new crops", "Soldiers who guarded the textile mills"], "Machine breakers.")
mc(LUD, "Where did the Luddites get their name?", "A mythical leader called Ned Ludd", ["A village called Luddington", "A Parliament member named Ludd", "A type of loom called a ludd"], "A Robin Hood-like figure.")
mc(LUD, "How did the British government respond to the Luddites?", "It sent troops and made machine breaking a capital crime", ["It banned all steam-powered machines in textile mills", "It legalized trade unions to calm the protesters", "It paid the workers to stop protesting"], "The death penalty.")
typed(LUD, "What free-market economic principles eroded old protections for workers?", "Laissez-faire", ["Laissez faire", "Free market"], "French for let it be.")
mc(LUD, "Why has machine breaking been called \"collective bargaining by riot\"?", "Unions were illegal, so riots applied pressure", ["Workers rioted to win seats in Parliament", "Owners hired rioters to smash competitors", "Riots were the official way to set wages"], "No legal negotiation.")
mc(LUD, "How did the Luddites anticipate later labor demands?", "They called for a minimum wage and unions", ["They called for an end to all industry and trade", "They called for rule by factory owners", "They called for a return to serfdom"], "Looking forward.")

# --- Migration
mc(MIG, "Which was a push factor for European emigration?", "Poverty at home", ["Cheap land available overseas", "Demand for labor in the Americas", "Fast and cheap steamship travel"], "What pushed people out.")
mc(MIG, "Which was a pull factor for European emigration?", "Demand for labor overseas", ["Rapid population growth at home", "Displacement of artisan work", "Poverty in rural villages"], "What drew people in.")
mc(MIG, "What happened to native peoples in the settler colonies of Australia and New Zealand?", "They were overwhelmed by conquest and disease", ["They absorbed the settlers into their nations", "They kept control of most of their land", "They moved to Europe in large numbers"], "The Maori, for example.")
mc(MIG, "Which country received the most European immigrants?", "The United States", ["Argentina", "Brazil", "Australia and New Zealand"], "The melting pot.")
mc(MIG, "Most European immigrants to Latin America went to which countries?", "Argentina and Brazil", ["Mexico and Peru", "Chile and Bolivia", "Cuba and Haiti"], "Two large southern nations.")
typed(MIG, "What national myth of assimilation did the United States develop?", "Melting pot", ["The melting pot"], "Metals blending together.")
mc(MIG, "How did earlier Protestant immigrants in the U.S. view later Catholic and Jewish arrivals?", "As inferior and \"un-American\"", ["As welcome fellow citizens", "As the true founders of the nation", "As more skilled than themselves"], "Blamed for crime and unrest.")
mc(MIG, "Where did millions of Russians and Ukrainians migrate after the serfs were freed?", "Siberia and Central Asia", ["Western Europe", "The United States", "The cities of the Ottoman Empire"], "Helped by the Trans-Siberian Railroad.")

# --- Variations
mc(VAR, "Which was a common outcome of industrialization everywhere?", "Growth of the middle class and factory workers", ["Growth of the landed aristocracy and the peasantry", "A return to rural, farming-based economies", "An end to all social conflict"], "Class structures changed.")
mc(VAR, "How did German industrialization differ from Britain's?", "It began with heavy industry and large cartels", ["It began with cotton textiles and small family firms", "It began with farming and village workshops", "It began with silver mining and banking"], "Iron, steel, and coal.")
typed(VAR, "What were the huge German companies that concentrated industrial production called?", "Cartels", ["Cartel"], "Starts with C.", "exact")

# --- United States
mc(US, "When did American industrialization grow most explosively?", "After the Civil War", ["Before the Revolution", "During the colonial era", "After World War II"], "The half century following a war.")
mc(US, "Which helped make the United States the leading industrial power?", "Huge size, resources, and a large home market", ["A powerful king who directed the whole economy", "Strict laws banning foreign investment", "A small population of skilled artisans"], "Size and stability.")
mc(US, "How did the U.S. government help industry?", "Railroad land grants and easy incorporation", ["Owning and running the major factories", "Banning private corporations entirely", "Setting every worker's wages by law"], "Indirect support.")
mc(US, "Which techniques did the United States pioneer?", "Mass production with the assembly line", ["Hand weaving in rural cottage workshops", "State planning of all production", "Guild control of skilled trades"], "Interchangeable parts.")
typed(US, "Which industrialist vowed to \"democratize the automobile\" with the Model T?", "Henry Ford", ["Ford"], "His name is on cars today.")
mc(US, "How were self-made industrialists like Carnegie and Rockefeller viewed in America?", "As cultural heroes", ["As enemies of the state", "As foreign agents", "As aristocratic nobles"], "Anyone could succeed.")
mc(US, "What happened in the 1877 railroad strike?", "Troops put down strikes over a wage cut", ["Workers took over the railroads for good", "Owners raised wages to end the strike", "Congress nationalized every railroad"], "Militias and federal troops.")
mc(US, "What was distinctive about U.S. working-class politics?", "No major socialist or workers' party emerged", ["A socialist party won the presidency", "Workers formed revolutionary soviets", "Unions became the national government"], "Compared with Europe.")
typed(US, "Which union of skilled workers avoided aligning with any political party?", "American Federation of Labor", ["AFL", "Federation of Labor"], "Its initials are AFL.")
mc(US, "Which helped keep socialism weak among American workers?", "A workforce divided by ethnicity and race", ["A workforce united by a single religion", "A government that banned all unions", "A lack of any large cities"], "Many nationalities.")
mc(US, "Who were the Populists?", "Farmers who attacked banks and monopolies", ["Workers who wanted a socialist revolution", "Industrialists who wanted fewer laws", "Immigrants who wanted to return home"], "South, West, and Midwest.")
typed(US, "Which reformers pushed for antitrust laws, sanitation standards, and wages-and-hours laws?", "Progressives", ["Progressive", "The Progressives"], "They wanted progress.")

# --- Russia
mc(RU, "What kind of government ruled Russia before 1905?", "An absolute monarchy under the tsar", ["A democratic republic with elections", "A constitutional monarchy with a parliament", "A council of elected workers"], "Answerable to God alone.")
mc(RU, "In Russia, where did social and economic change usually come from?", "From the state, from above", ["From farmers and businessmen below", "From foreign conquerors abroad", "From the Orthodox Church alone"], "Catching up with Europe.")
mc(RU, "Which military defeat pushed Russia to free its serfs?", "The Crimean War", ["The Napoleonic Wars", "The Seven Years' War", "The Thirty Years' War"], "Against Britain and France.")
mc(RU, "What did Russia's industrial takeoff focus on?", "Railroads and heavy industry", ["Cotton textiles and light goods", "Silver mining and banking", "Shipbuilding and whaling"], "Steel, coal, oil.")
mc(RU, "Why did Russian factory workers become so radical?", "Harsh conditions and no legal outlet for grievances", ["High wages and generous government pension benefits", "Strong unions that won many reforms", "Their large share of the population"], "No legal unions or parties.")
typed(RU, "What illegal Marxist party did educated Russians create in 1898?", "Russian Social Democratic Labor Party", ["Social Democratic Labor Party", "Social Democrats", "Social Democratic Party"], "Social + Democratic + Labor.")
mc(RU, "Which defeat helped spark the Revolution of 1905?", "A naval war with Japan", ["A war with the Ottomans", "A war with Britain and France", "A war with Germany"], "An East Asian power.")
typed(RU, "What were the workers' councils created during the 1905 revolution called?", "Soviets", ["Soviet"], "Russian for councils.", "exact")
typed(RU, "What national assembly did the tsar allow after the 1905 revolution?", "Duma", ["The Duma"], "Starts with D.", "exact")
typed(RU, "Who led the Bolsheviks to power in 1917?", "Lenin", ["Vladimir Lenin", "Vladimir Ilyich Ulyanov"], "Born Vladimir Ilyich Ulyanov.")
mc(RU, "What was most distinctive about Russia's industrialization?", "It led to violent revolution", ["It produced no working class at all", "It was led by elected labor parties", "It ended the power of the state"], "Only in Russia.")

# --- Latin America after independence
mc(LAA, "What condition did Latin America face right after independence?", "Devastation and empty treasuries", ["Booming mines and full national treasuries", "A single united government for the region", "Rapid industrial growth in every country"], "Destructive wars.")
mc(LAA, "What did Latin American conservatives want?", "Central rule allied with the Church", ["Federalism and attacks on the Church", "Revolution and land for peasants", "Socialism and workers' councils"], "The colonial status quo.")
mc(LAA, "What did Latin American liberals want?", "Federalism and limits on the Church", ["Central authority and Church power", "A return to Spanish colonial rule", "Rule by a single caudillo for life"], "Enlightenment values.")
typed(LAA, "What were the military strongmen who seized power in Latin America called?", "Caudillos", ["Caudillo"], "Starts with C.", "exact")
typed(LAA, "Which Mexican caudillo was president many separate times?", "Antonio Lopez de Santa Anna", ["Santa Anna", "Antonio López de Santa Anna", "Lopez de Santa Anna"], "Santa ...")
mc(LAA, "Who controlled most productive wealth after independence?", "Creole white men", ["Mestizo peasants", "Freed slaves", "Native communities"], "Oriented toward Europe.")
typed(LAA, "What were large Latin American plantations or estates called?", "Haciendas", ["Hacienda"], "Starts with H.", "exact")
typed(LAA, "What long Maya rebellion sought to drive Europeans and mestizos from their land?", "Caste War of Yucatan", ["Caste War", "Caste War of Yucatán"], "Named for a social system and a peninsula.")

# --- Facing the world economy
mc(LAE, "Which technologies tied Latin America more closely to Europe?", "Steamships and the underwater telegraph", ["Airplanes and transatlantic radio broadcasts", "Canals and horse-drawn wagons", "Printing presses and windmills"], "Shrinking time and distance.")
mc(LAE, "What was the main economic result of Latin America's integration into the world economy?", "An export boom of food and raw materials", ["A boom in exports of factory-made manufactured goods", "A sharp decline in foreign trade", "A wave of new national factories"], "Selling to industrial countries.")
mc(LAE, "What did Chile's copper supply?", "The electrical industry", ["The textile industry", "Tin can makers", "Fertilizer makers"], "Wiring.")
mc(LAE, "What was Bolivian tin used for?", "Making tin cans", ["Building railroads", "Electrical wiring", "Fertilizing crops"], "Canned food.")
mc(LAE, "Chilean nitrates and Peruvian guano were exported for use as", "fertilizer.", ["fuel.", "medicine.", "building stone."], "Growing crops.")
mc(LAE, "Wild rubber from the Amazon was in demand for", "bicycle and automobile tires.", ["electrical wiring and telegraphs.", "fertilizer and animal feed.", "cloth for the textile mills."], "Wheels.")
mc(LAE, "What did Latin America import in return for its exports?", "Textiles, machinery, and weapons", ["Raw cotton, coal, and iron ore", "Silver, guano, and rubber", "Coffee, sugar, and bananas"], "Manufactured goods.")
mc(LAE, "Which country invested the most in Latin America?", "Great Britain", ["Spain", "Japan", "The Russian Empire"], "It invested more in Argentina than in India.")
mc(LAE, "What was much foreign capital in Latin America used to build?", "Railroads carrying exports to the coast", ["Factories producing manufactured goods for export", "Schools and hospitals for the poor", "Canals linking the major capitals"], "Funnel exports to ports.")

# --- Becoming like Europe
typed(LAB2, "Which city billed itself as the \"Paris of South America\"?", "Buenos Aires", [], "Argentina's capital.", "exact")
mc(LAB2, "Why did Latin American governments recruit European immigrants?", "To make their populations more European", ["To build armies against the United States", "To replace the creole ruling class", "To end the export economy"], "\"Whitening.\"")
mc(LAB2, "Who benefited most from the export boom?", "Landowners and a small urban middle class", ["Peasants and rural laborers", "Native communities and freed slaves", "Industrial workers and unions"], "Small elites.")
mc(LAB2, "How did authoritarian governments respond to Latin American strikes?", "They crushed them, sometimes with mass killings", ["They welcomed them as healthy signs of national progress", "They legalized unions and raised wages", "They let workers run the mines"], "Cananea and Iquique.")
typed(LAB2, "Which Mexican dictator was overthrown in the Mexican Revolution?", "Porfirio Diaz", ["Diaz", "Porfirio Díaz", "Díaz"], "First name Porfirio.")
mc(LAB2, "What happened to many peasants during the export boom?", "They lost land and became dependent laborers", ["They gained land from the haciendas", "They moved to Europe to find work", "They became wealthy coffee exporters with large estates"], "Peons on haciendas.")
mc(LAB2, "Which leaders commanded peasant armies in the Mexican Revolution?", "Pancho Villa and Emiliano Zapata", ["Simón Bolívar and José de San Martín", "Porfirio Díaz and Santa Anna", "Miguel Hidalgo and José Morelos"], "Two famous revolutionaries.")
mc(LAB2, "Which did Mexico's Constitution of 1917 provide?", "Land redistribution and workers' rights", ["A restored monarchy and state church", "An end to all limits on foreigners", "Rule by the Catholic Church over all public schools"], "Minimum wage, eight-hour day.")
mc(LAB2, "How did the Mexican Revolution differ from the Russian Revolution?", "Its radical leaders never held national power", ["Its radicals took over the national government", "It had no peasant participation at all", "It spread revolution around the world"], "Villa and Zapata.")
mc(LAB2, "Why didn't Latin America industrialize?", "Elites favored exports and free trade", ["Latin America had no raw materials", "Foreign countries banned its factories", "Its workers refused to work in factories"], "Small market, no tariffs.")
typed(LAB2, "What term describes growth financed and controlled from abroad?", "Dependent development", ["Dependency", "Dependent"], "Depending on others.")
typed(LAB2, "Which U.S.-owned company dominated the \"banana republics\" of Central America?", "United Fruit Company", ["United Fruit"], "United ...")
mc(LAB2, "What caused Brazil's rubber boom to collapse?", "Rubber seeds were used for plantations in Malaysia", ["Synthetic rubber replaced natural rubber overnight", "Brazil's government banned all rubber exports", "A disease wiped out every rubber tree in Brazil"], "Seeds taken to Britain.")

# --- Reflections
mc(REF, "What problem does the reflection see in focusing on historical \"firsts\"?", "It turns history into a horse race", ["It ignores European achievements", "It makes history too short", "It focuses too much on Asia"], "Winners and losers.")
mc(REF, "How do world historians describe Britain's industrial breakthrough?", "An unplanned outcome of many decisions", ["A deliberate race Britain set out to win", "A plan designed by the British government", "A gift of technology from China"], "Not a self-conscious race.")
mc(REF, "How did many nineteenth-century Europeans interpret their technology?", "As proof of their own superiority", ["As a gift from Asian civilizations", "As a threat to their own culture", "As a temporary passing fashion"], "Machines as the measure of men.")

TERMS = [
 ["Industrial Revolution", "Transformation of production by new energy sources and technologies, beginning in Britain around 1750", ["industrialization"]],
 ["Energy crisis", "Shortage of wood and charcoal for fuel as populations grew in Europe, China, and Japan"],
 ["Fossil fuels", "Coal, oil, and natural gas, which replaced wind, water, wood, and muscle power", ["coal"]],
 ["Guano", "Seabird droppings from islands off Peru, used as fertilizer"],
 ["Steam engine", "Coal-fired engine that provided almost limitless power for machines, locomotives, and ships"],
 ["British textile industry", "Cotton cloth production, where Britain's first industrial innovations appeared", ["cotton textiles", "textiles"]],
 ["Second Industrial Revolution", "Later phase focused on chemicals, electricity, precision machinery, telegraphs, telephones, and rubber"],
 ["Culture of innovation", "Widespread belief that things could be endlessly improved"],
 ["Anthropocene", "The \"age of man,\" when human industry began reshaping the planet's ecology and atmosphere"],
 ["European miracle", "Explanation that something unique about Europe caused industrialization"],
 ["Industrial Enlightenment", "Eighteenth-century mix of scientific methods and belief in progress that encouraged invention"],
 ["Great Divergence", "View that Europe had no economic lead before about 1750, when it began to pull ahead of Asia"],
 ["Trade and empire", "Explanation that colonies and global trade gave Europe the resources and markets to industrialize"],
 ["Aristocracy", "Landowning nobility that declined as a class as industrial wealth grew", ["aristocrats"]],
 ["Middle class", "Businessmen and professionals who benefited most from industrialization", ["middle classes", "middle-class society"]],
 ["Liberals", "Supporters of constitutional government, private property, free trade, and limited reform"],
 ["Reform Bill of 1832", "British law that gave the vote to many middle-class men"],
 ["Self-Help", "Samuel Smiles's book praising hard work and blaming the poor for their poverty"],
 ["Ideology of domesticity", "Belief that the home was middle-class women's proper sphere and the public world men's", ["domesticity"]],
 ["Lower middle class", "Service workers such as clerks, salespeople, and secretaries"],
 ["Laboring classes", "Manual workers, about 70 percent of Britons, who suffered most from industrialization", ["working class", "workers"]],
 ["Urbanization", "The rapid growth of cities as people left the countryside"],
 ["Two nations", "Disraeli's description of the rich and poor as separate, unsympathetic worlds"],
 ["Gendered hierarchy of labor", "Men in skilled and supervisory jobs, women in low-skill jobs"],
 ["Friendly societies", "Working-class self-help groups offering insurance, funerals, and social life"],
 ["Trade unions", "Workers' organizations seeking better wages and conditions, legalized in Britain in 1824", ["unions", "trade union"]],
 ["Robert Owen", "Cotton manufacturer who built the model community of New Lanark"],
 ["New Lanark", "Owen's Scottish mill community with shorter hours, decent housing, and schooling"],
 ["Karl Marx", "German thinker who predicted capitalism would collapse in revolution, creating a classless society", ["Marx"]],
 ["Socialism", "Idea that workers or society as a whole, not private owners, should control production", ["socialist", "socialists"]],
 ["Scientific socialism", "Marx's claim to have found laws of history making socialist revolution inevitable"],
 ["Bourgeoisie", "Marx's term for the capitalist owning class"],
 ["Proletariat", "Marx's term for the industrial working class"],
 ["Labour Party", "British working-class party founded in the 1890s that favored peaceful reform"],
 ["Social democracy", "Peaceful, democratic path to socialism, strong in Britain and Germany"],
 ["Luddites", "Skilled artisans who smashed machines from 1811 to 1813"],
 ["Laissez-faire", "Free-market policy of minimal government interference in the economy"],
 ["Push and pull factors", "Reasons that drive people from home and draw them to new places"],
 ["Settler colonies", "Colonies such as Australia and New Zealand where European settlers overwhelmed native peoples"],
 ["Melting pot", "American national myth that immigrants blend into one people"],
 ["Cartels", "Huge German companies that concentrated industrial production"],
 ["Heavy industry", "Iron, steel, and coal production"],
 ["Mass production", "Making goods in huge numbers with interchangeable parts and assembly lines"],
 ["Culture of consumption", "Middle-class buying culture built on advertising, catalogs, and department stores"],
 ["Henry Ford", "Industrialist whose Model T aimed to \"democratize the automobile\""],
 ["Andrew Carnegie", "Steel magnate whose Homestead plant had twelve-hour days"],
 ["American Federation of Labor", "Conservative union of skilled workers that avoided party politics"],
 ["Socialism in the United States", "Weak movement; the Socialist Party won only a small share of votes"],
 ["Populists", "Farmers who attacked banks, monopolies, and both major parties"],
 ["Progressives", "Reformers who won antitrust, sanitation, and wages-and-hours laws"],
 ["Tsar", "Russia's absolute monarch", ["the tsar"]],
 ["Transformation from above", "Change initiated by the Russian state rather than by society"],
 ["Crimean War", "War whose defeat pushed Russia to free its serfs and modernize"],
 ["Russian Social Democratic Labor Party", "Illegal Marxist party founded in Russia in 1898"],
 ["Russian Revolution of 1905", "Uprising after defeat by Japan that forced the tsar to grant limited reforms"],
 ["Soviets", "Workers' councils formed during the Russian revolutions"],
 ["Duma", "Elected national assembly allowed in Russia after 1905"],
 ["Bolsheviks", "The most radical Russian socialist group, which seized power in 1917"],
 ["Lenin", "Bolshevik leader who called for a party of professional revolutionaries"],
 ["Conservatives (Latin America)", "Supporters of central authority, the colonial social order, and the Catholic Church", ["Conservatives"]],
 ["Liberals (Latin America)", "Supporters of federalism and reform who attacked Church power", ["Latin American liberals"]],
 ["Caudillos", "Military strongmen who seized power in Latin American countries"],
 ["Santa Anna", "Mexican caudillo who was president many separate times", ["Antonio López de Santa Anna"]],
 ["Creoles", "Latin American whites of European descent who kept control of land and business"],
 ["Haciendas", "Large estates or plantations owned by Latin American elites"],
 ["Caste War of Yucatán", "Long Maya rebellion to drive out European and mestizo intruders"],
 ["Latin American export boom", "Rapid growth of Latin American exports of food and raw materials after 1850", ["export boom"]],
 ["Foreign investment", "Capital from Britain, the U.S., and others that built Latin American railroads"],
 ["Porfirio Díaz", "Mexican dictator overthrown in the Mexican Revolution"],
 ["Mexican Revolution", "Revolution that overthrew Díaz and produced the 1917 constitution"],
 ["Pancho Villa and Emiliano Zapata", "Leaders of peasant armies in the Mexican Revolution", ["Pancho Villa", "Emiliano Zapata"]],
 ["Mexican Constitution of 1917", "Constitution promising land reform, workers' rights, and limits on the Church and foreigners"],
 ["Dependent development", "Economic growth financed from abroad and dependent on foreign decisions"],
 ["United Fruit Company", "U.S. company that dominated Central America's \"banana republics\""],
 ["Banana republics", "Central American countries dominated by U.S. fruit companies"],
]

# Matching game sets. Each pair must be one-to-one within its set.
MATCH = [
 {"id": "people", "title": "People", "left": "Person", "right": "Known for", "pairs": [
  ["Robert Owen", "Model industrial community at New Lanark"],
  ["Karl Marx", "Predicted capitalism would fall to revolution"],
  ["Samuel Smiles", "Wrote Self-Help, praising hard work"],
  ["Benjamin Disraeli", "Called the rich and poor \"two nations\""],
  ["Ned Ludd", "Mythical leader of the machine breakers"],
  ["Henry Ford", "Model T and the assembly line"],
  ["Andrew Carnegie", "Steel magnate with the Homestead plant"],
  ["John D. Rockefeller", "Self-made oil industrialist"],
  ["Lenin", "Led the Bolsheviks to power"],
  ["Clara Zetkin", "German socialist and feminist"],
  ["Santa Anna", "Mexican caudillo, president many times"],
  ["Porfirio Díaz", "Mexican dictator overthrown in revolution"],
  ["Emiliano Zapata", "Peasant leader in the Mexican Revolution"],
  ["Friedrich Engels", "Co-wrote The Communist Manifesto"],
 ]},
 {"id": "groups", "title": "Groups", "left": "Group", "right": "Who they were", "pairs": [
  ["Aristocracy", "Landowning nobles who declined as a class"],
  ["Middle class", "Businessmen and professionals who gained most"],
  ["Lower middle class", "Clerks, salespeople, and secretaries"],
  ["Laboring classes", "Manual workers who suffered most"],
  ["Friendly societies", "Workers' self-help groups for insurance"],
  ["Luddites", "Artisans who smashed new machines"],
  ["Labour Party", "British workers' party favoring reform"],
  ["American Federation of Labor", "Union of skilled workers that avoided politics"],
  ["Populists", "Farmers who attacked banks and monopolies"],
  ["Progressives", "Reformers who won antitrust and sanitation laws"],
  ["Bolsheviks", "Radical Russian socialists who took power"],
  ["Soviets", "Workers' councils in revolutionary Russia"],
  ["Caudillos", "Latin American military strongmen"],
  ["Creoles", "White elites who kept Latin America's wealth"],
 ]},
 {"id": "ideas", "title": "Ideas and terms", "left": "Idea", "right": "What it means", "pairs": [
  ["Ideology of domesticity", "The home is women's proper sphere"],
  ["Scientific socialism", "Marx's laws of history make revolution certain"],
  ["Social democracy", "A peaceful, democratic path to socialism"],
  ["Laissez-faire", "Government should not interfere in the economy"],
  ["Melting pot", "Immigrants blend into one American people"],
  ["Transformation from above", "Change led by the state, as in Russia"],
  ["Dependent development", "Growth financed and controlled from abroad"],
  ["Great Divergence", "Europe pulled ahead of Asia only after 1750"],
  ["European miracle", "Something unique in Europe caused industry"],
  ["Industrial Enlightenment", "Science plus belief in progress spurred invention"],
  ["Anthropocene", "The age when humans reshape the planet"],
  ["Mass production", "Assembly lines and interchangeable parts"],
  ["Gendered hierarchy of labor", "Men skilled and supervising, women low-skill"],
 ]},
 {"id": "places", "title": "Places and exports", "left": "Place", "right": "What it is known for", "pairs": [
  ["Great Britain", "The world's first industrial society"],
  ["New Lanark", "Robert Owen's model mill community"],
  ["Germany", "Heavy industry concentrated in cartels"],
  ["Siberia", "Destination of millions of Russian settlers"],
  ["Chile", "Copper and nitrates"],
  ["Bolivia", "Tin for cans"],
  ["Peru", "Guano for fertilizer"],
  ["Amazon", "Wild rubber for tires"],
  ["Brazil", "Coffee, and a rubber boom that collapsed"],
  ["Argentina", "Beef, and the most European immigrants in Latin America"],
  ["Buenos Aires", "The \"Paris of South America\""],
  ["Mexico", "The only nationwide revolution in Latin America"],
  ["Central America", "Bananas and the United Fruit Company"],
 ]},
 {"id": "terms", "title": "Key terms", "left": "Term", "right": "Definition", "terms": True},
]
