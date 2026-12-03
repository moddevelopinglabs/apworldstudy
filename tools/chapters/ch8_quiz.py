# Chapter 8 quiz bank, topics, and key terms.
# Multiple-choice rule: all four choices share a grammatical shape and similar length,
# so the right answer cannot be spotted by length. build_chapter.py checks this.

TOPICS = [
 ["A century of revolutions", "Global context", "s-context"],
 ["The North American Revolution", "American Revolution", "s-american"],
 ["The French Revolution", "French Revolution", "s-french"],
 ["Women and the French Revolution", "Women in France", "s-french-women"],
 ["Napoleon", "Napoleon", "s-napoleon"],
 ["The Haitian Revolution", "Haitian Revolution", "s-haiti"],
 ["Haiti's aftermath", "Haiti's legacy", "s-haiti-echoes"],
 ["Latin American revolutions", "Latin American revolutions", "s-latam"],
 ["Latin America after independence", "Latin American outcomes", "s-latam-outcomes"],
 ["Echoes of revolution", "Echoes", "s-echoes"],
 ["The abolition of slavery", "Abolition", "s-abolition"],
 ["Life after emancipation", "After emancipation", "s-after-slavery"],
 ["Nations and nationalism", "Nationalism", "s-nationalism"],
 ["Kinds of nationalism", "Kinds of nationalism", "s-nationalism-world"],
 ["Feminist beginnings", "Feminism", "s-feminism"],
 ["Kartini", "Kartini", "s-kartini"],
 ["Revolutions: pro and con", "Pro and con", "s-reflections"],
]
CTX, AM, FR, FW, NAP, HT, HTE, LA, LAO, ECH, ABO, AFT, NAT, NATW, FEM, KAR, REF = [t[0] for t in TOPICS]

QUIZ = []
def mc(sec, q, answer, wrong, hint):
    assert len(wrong) == 3
    QUIZ.append({"section": sec, "q": q, "answer": answer, "accepted": [answer], "hint": hint, "type": "mc", "wrong": wrong})
def typed(sec, q, answer, accepted, hint, kind="contains"):
    QUIZ.append({"section": sec, "q": q, "answer": answer, "accepted": [answer] + [a for a in accepted if a != answer], "hint": hint, "type": kind})

# --- Global context
mc(CTX, "Who asked in 1772 whether his era was \"the century of revolutions\"?", "Voltaire", ["Rousseau", "Locke", "Burke"], "A French Enlightenment writer from Chapter 7.")
mc(CTX, "Which upheaval was led by the Cossack commander Pugachev?", "A peasant revolt in Russia", ["A slave revolt in Jamaica", "A creole revolt in Mexico", "A Sufi revolt in Persia"], "He briefly proclaimed the end of serfdom.")
typed(CTX, "What were the wars and migrations that reshaped southern Africa in the early 1800s called?", "Mfecane", ["The mfecane"], "Means \"the crushing.\"", "exact")
mc(CTX, "Which war's costs pushed Britain to tax its colonies and France to tax its landowners?", "The Seven Years' War", ["The Thirty Years' War", "The Hundred Years' War", "The Napoleonic Wars"], "1754 to 1763.")
mc(CTX, "What made the wars behind the Atlantic revolutions different from earlier wars?", "They were fought around the globe", ["They were fought only at sea", "They were fought mainly in Asia", "They were fought without firearms"], "North America, the Caribbean, West Africa, South Asia.")
mc(CTX, "Which link between revolutions is described in the chapter?", "Bolívar received military aid from Haiti", ["Napoleon received money from Bolívar", "Jefferson received troops from Saint Domingue", "Toussaint received arms from Spain"], "The first Black government in the Americas helped him.")
typed(CTX, "What is the idea that the authority to govern comes from the people called?", "Popular sovereignty", ["Sovereignty of the people"], "Two words; the second means supreme power.")
typed(CTX, "Which English philosopher said the social contract lasts only while it serves the people?", "John Locke", ["Locke"], "1632 to 1704.")
mc(CTX, "Except in Haiti, who benefited most from the Atlantic revolutions?", "Propertied white men", ["Enslaved Africans", "Native Americans", "Working women"], "The \"middling classes.\"")
mc(CTX, "Why are the Atlantic revolutions often called \"democratic revolutions\"?", "They extended political rights further than before", ["They gave every adult the right to vote at once", "They ended monarchy everywhere in the world", "They required all citizens to serve in government"], "The overall thrust, not the immediate result.")
mc(CTX, "Which 1948 document echoed the ideals of the Atlantic revolutions?", "The Universal Declaration of Human Rights", ["The founding Charter of the League of Nations", "The Treaty of Versailles", "The Communist Manifesto"], "Adopted by the United Nations.")
mc(CTX, "How did Asian and Middle Eastern states usually respond to a bad ruler at this time?", "By replacing him with a better monarch", ["By electing a representative assembly", "By writing a republican constitution", "By declaring popular sovereignty"], "Republics were almost unimaginable there.")

# --- American Revolution
mc(AM, "Why is the American Revolution sometimes called a conservative movement?", "It aimed to keep liberties colonists already had", ["It aimed to restore the power of the British king", "It aimed to protect the Church of England", "It aimed to bring back a titled nobility"], "Preserve, not create.")
mc(AM, "What did colonial assemblies achieve before the 1760s?", "Something close to self-government", ["Full representation in Parliament", "Independence from British trade laws", "Control over British foreign policy"], "Britain was distracted elsewhere.")
mc(AM, "Which feature made colonial society more open than European society?", "No titled nobility or single established church", ["No slavery anywhere in the thirteen colonies", "Equal political rights for white women", "A legal ban on wealthy landowners"], "Social life was freer, but not for everyone.")
mc(AM, "What triggered the American Revolution?", "New British taxes imposed without colonial consent", ["A British attempt to free enslaved people", "A peasant uprising against wealthy colonial landlords", "A French invasion of the thirteen colonies"], "No representation in Parliament.")
mc(AM, "Which country gave the American revolutionaries major military help?", "France", ["Spain", "Russia", "Prussia"], "Britain's great rival.")
mc(AM, "How did the revolution change voting in the new states?", "Property requirements were lowered for white men", ["Women gained the vote in every state", "Enslaved men gained the vote across the whole South", "Voting was limited to former army officers"], "More small farmers and artisans were elected.")
mc(AM, "What happened to slavery after the American Revolution?", "It faded in the North but stayed in the South", ["It ended everywhere under the new Constitution", "It ended in the South but grew in the North", "It ended after a slave revolt in Virginia"], "Where it counted for little versus much.")
mc(AM, "Whose land was seized during the American Revolution?", "Loyalists who fled", ["Wealthy patriots", "Church leaders", "Small farmers"], "Otherwise property stayed the same.")
mc(AM, "Which feature of the U.S. Constitution came from Enlightenment ideas?", "Checks and balances", ["A hereditary nobility", "An official state church", "A royal veto"], "Montesquieu's idea.")
mc(AM, "Who later drew inspiration from the Declaration's \"right to revolution\"?", "Simón Bolívar and Ho Chi Minh", ["Napoleon and Louis XVI", "Robespierre and Edmund Burke", "Osei Bonsu and Tupac Amaru"], "One Latin American, one Vietnamese.")
typed(AM, "What 1776 document launched the American struggle for independence?", "Declaration of Independence", ["The Declaration of Independence"], "Not the Constitution.")

# --- French Revolution
mc(FR, "Why did Louis XVI call the Estates General in 1789?", "To raise taxes for a nearly bankrupt government", ["To declare war on Britain over its American colonies", "To abolish slavery in the French Caribbean", "To elect a new king after a disputed death"], "Aiding the Americans had been expensive.")
mc(FR, "Who made up the Third Estate?", "Commoners", ["Clergy", "Nobles", "Royal officials"], "Everyone outside the first two estates.")
mc(FR, "About what share of France's people belonged to the First and Second Estates?", "About 2 percent", ["About 20 percent", "About 50 percent", "About 75 percent"], "A tiny privileged minority.")
typed(FR, "What did the Third Estate's representatives call themselves when they claimed lawmaking power?", "National Assembly", ["The National Assembly"], "Two words, the first about the nation.")
typed(FR, "Which 1789 French document said men are \"born and remain free and equal in rights\"?", "Declaration of the Rights of Man and Citizen", ["Rights of Man and Citizen", "Rights of Man", "Declaration of the Rights of Man"], "Rights of ...")
mc(FR, "How did the main source of conflict in the French Revolution differ from the American one?", "It came from conflicts inside French society", ["It came from a war with a distant colony", "It came from a dispute over religious belief", "It came from an invasion by the British"], "Nobles, middle class, workers, and peasants.")
mc(FR, "What hit ordinary city people in France especially hard in the late 1780s?", "Rising bread prices and unemployment", ["A ban on new churches and schools", "A sudden collapse in sugar prices", "The loss of the right to vote"], "Food and work.")
mc(FR, "What did French peasants burn during the revolution?", "Records of their dues", ["Their own harvests", "Royal palaces", "Church Bibles"], "The paperwork of their obligations.")
mc(FR, "Which revolution was the French one most like, according to the textbook?", "The later Russian and Chinese revolutions", ["The earlier American Revolution", "The later Latin American independence wars", "The earlier English Reformation"], "Profound social upheavals.")
typed(FR, "Who led the Terror through the Committee of Public Safety?", "Robespierre", ["Maximilien Robespierre"], "He was guillotined himself in 1794.")
mc(FR, "What was the device used for executions during the Terror?", "The guillotine", ["The gallows", "The firing squad", "The pillory"], "A falling blade.")
mc(FR, "What marked a fresh start for France in 1792?", "A new calendar beginning with Year 1", ["A new king chosen by the National Assembly", "A new church headed by the pope", "A new capital built at Versailles"], "Time itself restarted.")
mc(FR, "How did the French revolutionaries reorganize the country's administration?", "Into 83 departments with new names", ["Into 13 states with elected governors", "Into 3 estates with separate laws", "Into 50 provinces led by nobles"], "Rationalized territorial units.")
mc(FR, "What replaced the Catholic Church in recording births, marriages, and deaths?", "The state", ["The army", "The guilds", "The nobility"], "Secularization.")
mc(FR, "What was Notre Dame Cathedral briefly turned into?", "A Temple of Reason", ["A royal prison", "A barracks for the National Guard", "A public market"], "An Enlightenment ideal.")
mc(FR, "How big was the army revolutionary France built?", "About 800,000 men", ["About 80,000 men", "About 8,000 men", "About 8 million men"], "The world's largest at the time.")

# --- Women
mc(FW, "Why did about 7,000 Parisian women march on Versailles in October 1789?", "They were desperate about the bread shortage", ["They demanded the right to vote", "They wanted to rescue the king from the National Assembly", "They protested the sale of church lands"], "Food, and the royal family.")
mc(FW, "What fortress did women help storm in July 1789?", "The Bastille", ["The Louvre", "Versailles", "The Tuileries"], "A prison symbolizing the old regime.")
typed(FW, "Which French playwright insisted that \"woman is born free and lives equal to man in her rights\"?", "Olympe de Gouges", ["de Gouges", "Gouges"], "First name Olympe.")
mc(FW, "What did one petition call women?", "The Third Estate of the Third Estate", ["The First Estate of the Republic", "The mothers of the new nation", "The citizens of the old regime"], "Class plus gender.")
mc(FW, "What did France's all-male legislature do to women's clubs in 1793?", "Banned them", ["Funded them", "Merged them", "Elected them"], "Politics was declared men's business.")
mc(FW, "Which group did revolutionary France still deny political rights to?", "Women", ["Jews", "Protestants", "Commoners"], "The others gained rights or freedoms.")
mc(FW, "What long-term effect did the French Revolution have on women's rights?", "It opened the question for open debate", ["It gave French women the vote", "It closed the debate for good", "It made women eligible for the army"], "Foundations of modern feminism.")

# --- Napoleon
mc(NAP, "How did French revolutionary influence mainly spread, compared with American influence?", "Through military conquest", ["Through trade agreements", "Through missionary work", "Through student exchanges"], "Napoleon's armies.")
mc(NAP, "Which part of the revolution did Napoleon keep?", "Civil equality and a secular law code", ["Universal male suffrage and free elections", "The ban on the Catholic Church", "The Terror and the Committee of Public Safety"], "He kept equality but not liberty.")
mc(NAP, "How is Napoleon's rule best summed up?", "Equality kept, liberty ended", ["Liberty kept, equality ended", "Monarchy restored, Church banned", "Democracy kept, army disbanded"], "A military dictatorship.")
mc(NAP, "How did Napoleon's empire encourage nationalism?", "Resentment of French rule built national feeling", ["He divided Europe into separate ethnic homelands for each people", "He taught French as a second language", "He gave each nation its own king"], "Resistance to conquest.")
mc(NAP, "Which powers did most to bring down Napoleon?", "Russia and Britain", ["Spain and Portugal", "Prussia and Austria", "Haiti and Mexico"], "National resistance from east and west.")
mc(NAP, "Which country did Napoleon invade in 1798?", "Egypt", ["India", "China", "Persia"], "It led to modernizing reforms there.")
typed(NAP, "Which general seized power in France in 1799?", "Napoleon Bonaparte", ["Napoleon", "Bonaparte"], "He ruled until 1815.")

# --- Haiti
typed(HT, "What was the French colony that became Haiti called?", "Saint Domingue", ["Saint-Domingue", "St. Domingue", "Santo Domingo"], "Saint ...")
mc(HT, "About what share of the world's sugar did Saint Domingue produce?", "About 40 percent", ["About 4 percent", "About 15 percent", "About 90 percent"], "It was the richest colony in the world.")
mc(HT, "About how many enslaved people lived in Saint Domingue?", "About 500,000", ["About 40,000", "About 30,000", "About 5 million"], "The vast majority of the population.")
typed(HT, "What were Saint Domingue's poor whites called?", "Petits blancs", ["Petit blancs", "Petits-blancs"], "French for \"little whites.\"", "exact")
typed(HT, "What were Saint Domingue's free people of color called in French?", "Gens de couleur libres", ["Gens de couleur", "Gens de couleur libre"], "People of color, free.")
mc(HT, "What did the grands blancs want from the French Revolution?", "More self-rule and freer trade", ["Freedom for all enslaved people", "Equal rights for free people of color", "Rule by the French king alone"], "Rich planters' interests.")
mc(HT, "What did free people of color want from the French Revolution?", "Equal rights for all free people", ["Self-rule only for rich planters", "Equality only among white men", "A return to royal absolutism"], "Regardless of race.")
mc(HT, "What rumor helped trigger the 1791 slave uprising?", "That the king had already ended slavery", ["That Britain had invaded the colony", "That the planters planned a massacre", "That Spain had bought the colony"], "Something about the French king.")
typed(HT, "Which former slave led the Haitian Revolution?", "Toussaint Louverture", ["Toussaint", "Toussaint L'Ouverture", "Louverture"], "First name Toussaint.")
mc(HT, "Why is the Haitian Revolution unique in world history?", "It was the only fully successful slave revolt", ["It was the first revolution to use a guillotine", "It was the only revolution led by a king", "It was the first revolution in South America"], "The last became first.")
mc(HT, "What does the name \"Haiti\" mean in the Taino language?", "Mountainous", ["Free land", "Black nation", "Sugar island"], "About the landscape.")
typed(HT, "Who declared Haiti's independence on January 1, 1804?", "Jean-Jacques Dessalines", ["Dessalines"], "Toussaint's successor.")
mc(HT, "How did Haiti define its citizens in law?", "All as black and legally equal", ["By wealth and property ownership", "By descent from French settlers", "By loyalty to the French king"], "A direct challenge to color hierarchies.")
mc(HT, "What happened to Haiti's economy after independence?", "It became a land of small farmers", ["It became the world's sugar leader", "It became an industrial power", "It became a British trading post"], "Plantations were destroyed and land redistributed.")

# --- Haiti's aftermath
mc(HTE, "What did France force Haiti to pay in 1825?", "An independence debt", ["A war reparation to Spain", "A tax on coffee exports", "A fee to join the UN"], "Compensation for lost \"property.\"")
mc(HTE, "What did \"Remember Haiti\" mean to white elites?", "A warning against uprisings from below", ["A call to free their own slaves before a revolt", "A slogan for trading with Haiti", "A reminder to honor Toussaint"], "Horror, not admiration.")
mc(HTE, "How did the Haitian Revolution expand slavery elsewhere?", "Cuban sugar output grew to replace Haiti's", ["Haiti began buying slaves from Brazil", "Britain moved its plantations to Haiti", "France built new plantations in Haiti"], "Another Caribbean island.")
mc(HTE, "Which U.S. land deal followed Napoleon's defeat in Haiti?", "The Louisiana Purchase", ["The Gadsden Purchase", "The Alaska Purchase", "The Oregon Treaty"], "Several slave states were carved from it.")

# --- Latin America
typed(LA, "What were native-born elites of European descent in Spanish America called?", "Creoles", ["Creole", "Criollos", "Criollo"], "Starts with C.")
mc(LA, "Why did Spanish America's independence movements start later than North America's?", "Its colonies were more divided and ruled more harshly", ["Its colonies had no knowledge of Enlightenment ideas", "Its colonies were too wealthy to want independence", "Its colonies were protected by the British navy"], "Class, race, and authoritarian rule.")
mc(LA, "What event in 1808 forced Latin Americans to act?", "Napoleon's invasion of Spain and Portugal", ["The death of Simón Bolívar in Caracas", "The start of the Haitian Revolution", "The British ban on the slave trade"], "Royal authority collapsed.")
mc(LA, "Where did the Portuguese royal family flee in 1808?", "Brazil", ["Cuba", "Mexico", "Haiti"], "A Portuguese colony.")
typed(LA, "What was the 1810 peasant uprising in Mexico led by two priests called?", "Hidalgo-Morelos rebellion", ["Hidalgo Morelos rebellion", "Hidalgo-Morelos", "Hidalgo rebellion"], "Named for both priests.")
mc(LA, "Who crushed the Hidalgo-Morelos rebellion?", "Creole landowners backed by the Church", ["Haitian soldiers sent across the sea by Dessalines", "British troops sent from Jamaica", "Native American armies from Peru"], "Alarmed elites.")
typed(LA, "Who led the 1780s Native American revolt in Peru, claiming descent from the last Inca emperor?", "Tupac Amaru", ["Tupac Amaru II", "Túpac Amaru"], "Named after an Inca ruler.")
mc(LA, "What \"great fear\" shaped the Latin American independence movements?", "Social rebellion from below", ["A French invasion of the Andes", "A return of the Inca Empire", "An alliance of Spain and Britain"], "Elites feared the majority.")
typed(LA, "Which independence leader, from Venezuela, admired George Washington?", "Simon Bolivar", ["Bolivar", "Simón Bolívar", "Bolívar"], "\"The Liberator.\"")
typed(LA, "Which Argentine general led independence struggles alongside Bolívar?", "Jose de San Martin", ["San Martin", "San Martín", "José de San Martín"], "San ...")
mc(LA, "What was \"nativism\" in the Latin American revolutions?", "Calling everyone born in the Americas an Americano", ["Restoring power to Native American nobles", "Banning anyone of African descent from voting or holding office", "Bringing back the Inca and Aztec religions"], "The enemy was those born in Spain or Portugal.")

# --- Latin American outcomes
mc(LAO, "What happened to colonial society in Spanish America after independence?", "It was largely preserved", ["It was mostly destroyed", "It was mostly Africanized", "It was mostly industrialized"], "The state fell; the society stayed.")
mc(LAO, "How did women fare after Latin American independence?", "They stayed excluded from political life", ["They won the vote across most new states", "They became most of the new officer corps", "They gained equal property rights by law"], "Despite their participation.")
mc(LAO, "About how many women were executed in Colombia for disloyalty to the Crown?", "About forty-eight", ["About four", "About four hundred", "About four thousand"], "Dozens.")
mc(LAO, "Why did the Spanish colonies not unite into one country?", "Distance, geography, and regional identities", ["A treaty banned unity under Spanish law", "Bolívar preferred many small, separate republics", "The United States forbade a union"], "Nothing like the compact thirteen colonies.")
mc(LAO, "What did Bolívar mean when he wrote that revolutionaries had \"ploughed the sea\"?", "Their efforts had come to nothing", ["Their navy had defeated Spain", "Their trade had crossed the Atlantic", "Their farms had fed the nation"], "Plowing water leaves no furrow.")
mc(LAO, "How did the Americas' fortunes reverse after independence?", "The United States grew richer than Latin America", ["Latin America grew richer than the United States", "Both regions became colonies of Britain", "Both regions abolished slavery at once"], "The former backwater pulled ahead.")

# --- Echoes
mc(ECH, "How did losing its American colonies affect Britain?", "It turned British attention toward Asia", ["It ended Britain's interest in empire", "It made Britain an ally of France", "It caused Britain to abolish its navy"], "India and the Opium Wars.")
mc(ECH, "By 1914, what had most Western states granted?", "Universal male suffrage", ["Universal female suffrage", "An end to all monarchies", "Free university education"], "All adult men could vote.")
typed(ECH, "What was the failed 1825 uprising of Russian army officers seeking a constitution called?", "Decembrist revolt", ["Decembrist", "Decembrists", "Decembrist uprising"], "Named for the month.")
mc(ECH, "Which three movements grew out of the Atlantic revolutions?", "Abolition, nationalism, and feminism", ["Socialism, fascism, and imperialism", "Pietism, Methodism, and deism", "Mercantilism, feudalism, and absolutism"], "Against slavery, foreign rule, and male dominance.")

# --- Abolition
mc(ABO, "Which religious group first spoke out strongly against slavery?", "Quakers", ["Jesuits", "Calvinists", "Anglicans"], "Later joined by Protestant evangelicals.")
mc(ABO, "What economic argument made abolition easier to accept?", "Free-labor economies were thriving", ["Sugar prices had fallen to zero", "Enslaved labor had become illegal", "Factories needed enslaved workers"], "England and New England.")
typed(ABO, "Which 1831 to 1832 revolt of about 60,000 enslaved people pushed Britain toward abolition?", "Great Jamaica Revolt", ["Jamaica Revolt", "Jamaican revolt", "Great Jamaican Revolt"], "An island in the British Caribbean.")
mc(ABO, "Which tactic did British abolitionists use?", "Boycotts of slave-grown sugar", ["Armed raids on plantations", "Strikes in British factories", "Bombings of slave ships"], "Consumers refused a product.")
typed(ABO, "Where did the British navy free the captives it took from illegal slave ships?", "Freetown", ["Free Town", "Sierra Leone"], "A West African settlement with a telling name.")
mc(ABO, "Which country was the last in the Americas to abolish slavery?", "Brazil", ["Cuba", "Peru", "Mexico"], "In 1888.")
typed(ABO, "Which West African king asked why the British now thought bad what they once thought good?", "Osei Bonsu", ["Bonsu"], "King of Asante.")
mc(ABO, "Where did slavery end only through a long civil war?", "The United States", ["Brazil and Cuba", "The British Caribbean", "The Russian Empire"], "1861 to 1865.")
mc(ABO, "How did Russia's end of serfdom differ from Britain's end of slavery?", "It came by decree, not public pressure", ["It came by a slave revolt, not by legislation", "It came by war, not negotiation", "It came by treaty, not decree"], "From above.")

# --- After emancipation
mc(AFT, "Where, besides Haiti, did some freed people become independent peasant farmers?", "Jamaica", ["Virginia", "Brazil", "Cuba"], "Where unoccupied land was available.")
typed(AFT, "What dependent labor system replaced slavery in the southern United States?", "Sharecropping", ["Sharecroppers", "Sharecropper"], "Sharing the crop.")
mc(AFT, "Who replaced freed slaves on many plantations?", "Indentured workers from India and China", ["Enslaved workers from West Africa", "Convicts transported from British and Irish prisons", "Serfs brought over from Russia"], "A new wave of migration.")
mc(AFT, "What did emancipation usually mean for former slaves?", "\"Nothing but freedom\"", ["Free land and equal votes", "Full pay for past labor", "Return passage to Africa"], "No land, little power.")
mc(AFT, "What burden did Russia's freed serfs face?", "Redemption payments for their land", ["Military service for life", "Export taxes on their grain", "Bans on leaving their villages"], "They had to pay for the land they got.")
mc(AFT, "How did the end of the Atlantic slave trade affect slavery inside Africa?", "Cheaper slaves were used more within Africa", ["Slavery ended across Africa at once", "Africans began exporting slaves to Asia", "African states banned all forced labor"], "Producing export crops.")
mc(AFT, "How did slavery end in the Islamic world?", "Gradually, under international pressure", ["Suddenly, by a single sultan's decree", "Through a mass grassroots movement", "Through Haitian military pressure"], "No popular antislavery movement arose there.")

# --- Nationalism
mc(NAT, "What were most people's main loyalties before the age of nationalism?", "Local: clan, village, or region", ["National: the whole country", "Global: all of humanity", "Imperial: the ruling dynasty only"], "Small and close to home.")
typed(NAT, "What was France's 1793 mass draft of the whole nation called?", "Levee en masse", ["Levée en masse", "Levee"], "French for a mass levy.")
mc(NAT, "How did printing help build nations?", "It standardized dialects into shared languages", ["It spread one universal language worldwide", "It ended the use of local dialects by law", "It replaced languages with images"], "A reading public sharing a language.")
mc(NAT, "How did nationalist leaders usually present the nation?", "As an old identity reawakened", ["As a brand-new invention", "As a gift from foreign rulers", "As a temporary alliance"], "Even though it was largely constructed.")
mc(NAT, "Which peoples sought independence from the Ottoman Empire?", "Greeks and Serbs", ["Poles and Ukrainians", "Czechs and Hungarians", "Irish and Scots"], "In the Balkans.")
typed(NAT, "What late 1800s movement sought a homeland for Europe's Jews in Palestine?", "Zionism", ["Zionist", "Zionist movement"], "Named for a hill in Jerusalem.")
mc(NAT, "Which war killed about half of Paraguay's population?", "The War of the Triple Alliance", ["The Mexican–U.S. War", "The Haitian war against Napoleon's army", "The Thirty Years' War"], "Argentina, Brazil, and Uruguay against Paraguay.")

# --- Kinds of nationalism
mc(NATW, "What happened when Russia imposed the Russian language on its empire?", "Ukrainian, Polish, and Finnish nationalism grew", ["Every subject people adopted Russian identity", "Russia gave up its non-Russian territories", "The tsar was overthrown in a single year"], "It backfired.")
typed(NATW, "What kind of nationalism defined the nation by territory and let newcomers assimilate?", "Civic nationalism", ["Civic"], "From the Latin for citizen.")
mc(NATW, "Which country is the textbook's example of nationalism defined by race?", "Germany", ["France", "the United States", "Argentina"], "It excluded Jews.")
mc(NATW, "How did conservatives use nationalism?", "To fight socialism and feminism", ["To spread democracy and free elections abroad", "To end the monarchy", "To support free trade"], "Those movements supposedly divided the nation.")
mc(NATW, "Which 1870s movement opposed British and French interference in Egypt?", "Egypt for the Egyptians", ["Society for Egyptian Independence", "Nile Freedom League", "Cairo Congress"], "A slogan, not a party name.")
typed(NATW, "What Indian organization, founded in 1885, expressed the idea of an Indian nation?", "Indian National Congress", ["National Congress", "Congress"], "Three words.")
mc(NATW, "Where outside the West did nationalism gain broad support before 1900?", "Egypt and Japan", ["India and China", "Persia and Siam", "Ethiopia and Korea"], "Elsewhere it waited until the 1900s.")

# --- Feminism
typed(FEM, "Which English writer published A Vindication of the Rights of Woman?", "Mary Wollstonecraft", ["Wollstonecraft"], "Also in Chapter 7.")
mc(FEM, "Where was the first organized feminist convention held, in 1848?", "Seneca Falls, New York", ["Paris, France", "London, England", "Wellington, New Zealand"], "A small U.S. town.")
typed(FEM, "Who drafted the Seneca Falls statement that \"all men and women are created equal\"?", "Elizabeth Cady Stanton", ["Stanton", "Cady Stanton"], "She also wrote a Women's Bible.")
mc(FEM, "What did Western feminist movements focus on by the 1870s?", "The vote", ["The draft", "Divorce", "Clothing"], "Suffrage.")
mc(FEM, "Which group used violent tactics such as smashing windows for women's suffrage?", "Britain's Women's Social and Political Union", ["America's National Woman Suffrage Association", "France's Society for Women's Education", "Brazil's Women's Newspaper Collective"], "Emily Davison belonged to the British movement.")
mc(FEM, "Which country first gave all adult women the vote, in 1893?", "New Zealand", ["Finland", "the United States", "France"], "In the Pacific.")
mc(FEM, "Who professionalized nursing in Britain?", "Florence Nightingale", ["Jane Addams", "Elizabeth Cady Stanton", "Huda Sharawi"], "Not the founder of social work.")
mc(FEM, "Who virtually invented social work in the United States?", "Jane Addams", ["Florence Nightingale", "Elizabeth Cady Stanton", "Mary Wollstonecraft"], "Not the nursing pioneer.")
typed(FEM, "What kind of feminism based women's rights on their role as mothers?", "Maternal feminism", ["Maternal"], "From the Latin for mother.")
mc(FEM, "Which play shocked Europe when its heroine left her husband and children?", "A Doll's House", ["The Marriage of Figaro", "A Vindication", "The Solitude of Self"], "By Henrik Ibsen, 1879.")
mc(FEM, "Which Egyptian feminist threw her veil into the sea in 1923?", "Huda Sharawi", ["Empress Haruko", "Olympe de Gouges", "Kartini"], "Founder of Egypt's first feminist organization.")
mc(FEM, "What did opponents claim about education for women?", "It would harm their reproductive health", ["It would make them better wives", "It would make women too religious and too obedient", "It would end the need for schools"], "Some doctors and academics said so.")

# --- Kartini
mc(KAR, "Where did Kartini live?", "Java, in the Dutch East Indies", ["Luzon, in the Spanish Philippines", "Bengal, in British India", "Annam, in French Indochina"], "Today's Indonesia.")
mc(KAR, "Why did Kartini leave school at twelve?", "Custom required girls to be secluded", ["Her family moved to the Netherlands", "The Dutch closed all native schools", "She failed her entrance exams"], "Javanese Muslim custom.")
mc(KAR, "What did Kartini object to in Dutch colonial rule?", "Its racism", ["Its schools", "Its books", "Its language"], "The \"despised brown race.\"")
mc(KAR, "What was Kartini's main dream?", "To open a school for girls in Java", ["To become the first woman governor of the colony", "To marry a Dutch official", "To lead an armed revolt"], "Education.")
mc(KAR, "How is Kartini remembered in Indonesia?", "As a pioneer of feminism and nationalism", ["As the founder of an independent state", "As a defender of Dutch colonial rule", "As the first woman elected to office"], "Kartini schools honor her.")

# --- Reflections
mc(REF, "How did conservatives see society?", "As an organism that changes slowly", ["As a machine that can be rebuilt", "As a contract that can be torn up", "As a market that sets its own laws"], "Not a machine.")
typed(REF, "Which British statesman argued in 1790 that the French should reform gradually instead of building on abstract rights?", "Edmund Burke", ["Burke"], "He had supported the American revolutionaries.")
mc(REF, "What did supporters of revolution say about its violence?", "Injustice was kept in place by violence too", ["Revolutions were never really violent", "Violence was an ancient tradition worth preserving", "Only kings had used violence before"], "The status quo was violent as well.")
mc(REF, "Which argument did critics make against revolutions?", "Gradual reform was already bringing change", ["Revolutions always failed to change anything", "Kings had already granted universal suffrage", "Enlightenment ideas had been fully disproven"], "Feudalism and slavery were ending anyway.")

TERMS = [
 ["Atlantic revolutions", "The connected revolutions in North America, France, Haiti, and Latin America, roughly 1775 to 1825"],
 ["Seven Years' War", "Global war (1754 to 1763) between Britain and France whose costs led to new taxes that helped spark revolution"],
 ["Pugachev's revolt", "Cossack-led peasant uprising in Russia (1773 to 1774) that briefly proclaimed the end of serfdom"],
 ["Mfecane", "\"The crushing\": wars and migrations that reshaped southern Africa in the early 1800s"],
 ["Popular sovereignty", "The idea that the authority to govern comes from the people, not from God or tradition"],
 ["Social contract", "Locke's idea that government is an agreement with the people that lasts only while it serves them"],
 ["Republic", "A state governed by elected representatives of the people rather than a monarch"],
 ["Democratic revolutions", "A name for the Atlantic revolutions, because they extended political rights further than before"],
 ["American Revolution", "Colonial break from Britain (1775 to 1787) that changed politics more than society"],
 ["Declaration of Independence", "1776 American document that proclaimed independence and a \"right to revolution\""],
 ["U.S. Constitution", "1787 federal constitution with a Bill of Rights, checks and balances, and separation of church and state"],
 ["Loyalists", "Colonists who stayed loyal to Britain; many fled and had their land seized"],
 ["Estates General", "Old French assembly of clergy, nobles, and commoners called by Louis XVI in 1789"],
 ["Third Estate", "Commoners, about 98 percent of the French population"],
 ["National Assembly", "Body formed by the Third Estate in 1789 that claimed sole power to make France's laws"],
 ["Declaration of the Rights of Man and Citizen", "1789 French statement that men are born and remain free and equal in rights"],
 ["Ancien régime", "The \"old regime\" of France before the revolution"],
 ["Louis XVI", "French king who called the Estates General and was executed in 1793"],
 ["Marie Antoinette", "French queen executed in 1793"],
 ["The Terror", "Radical phase (1793 to 1794) when tens of thousands of suspected enemies were executed"],
 ["Robespierre", "Radical leader of the Committee of Public Safety during the Terror; guillotined in 1794"],
 ["Committee of Public Safety", "Revolutionary body that ran the Terror"],
 ["Guillotine", "Beheading device used for executions during the French Revolution"],
 ["Bastille", "Paris fortress and prison stormed in July 1789, a symbol of the old regime"],
 ["March on Versailles", "October 1789 march by about 7,000 Parisian women over bread that forced the royal family to Paris"],
 ["Olympe de Gouges", "French playwright who demanded that women be recognized as equal to men in rights"],
 ["Napoleon Bonaparte", "General who seized power in 1799, kept equality but ended liberty, and conquered much of Europe"],
 ["Napoleonic Code", "Napoleon's secular law code, which spread legal equality for men across his empire"],
 ["Saint Domingue", "France's richest colony, which became Haiti"],
 ["Grands blancs", "Wealthy white planters, merchants, and lawyers in Saint Domingue"],
 ["Petits blancs", "Poor whites in Saint Domingue who wanted equal citizenship for all whites"],
 ["Gens de couleur libres", "Free people of color in Saint Domingue, many of mixed race"],
 ["Haitian Revolution", "Slave revolt (1791 to 1804) that ended slavery and French rule, the only fully successful slave revolt in history"],
 ["Toussaint Louverture", "Former slave who led the Haitian Revolution"],
 ["Jean-Jacques Dessalines", "Haiti's first head of state, who declared independence on January 1, 1804"],
 ["Independence debt", "Payment France forced on Haiti in 1825 for lost colonial \"property\"; paid off only in 1947"],
 ["\"Remember Haiti\"", "Phrase expressing white elites' fear of revolution from below"],
 ["Louisiana Purchase", "U.S. purchase of French territory after Napoleon's defeat in Haiti"],
 ["Creoles", "Native-born elites of European descent in Spanish America"],
 ["Peninsulares", "Whites born in Spain, at the top of colonial society"],
 ["Casta system", "The racial hierarchy of colonial Latin America"],
 ["Latin American revolutions", "Independence wars (1808 to 1826) led by creole elites that ended colonial rule but kept colonial society"],
 ["Hidalgo-Morelos rebellion", "1810 to 1811 Mexican peasant uprising led by two priests and crushed by creoles and the Church"],
 ["Tupac Amaru", "Leader of a 1780s Native revolt in Peru who claimed descent from the last Inca emperor"],
 ["Simón Bolívar", "Venezuelan independence leader whose dream of a united South America failed"],
 ["José de San Martín", "Argentine general who led independence struggles"],
 ["Nativism", "Creole strategy of calling everyone born in the Americas an Americano against those born in Spain or Portugal"],
 ["Decembrist revolt", "Failed 1825 uprising by Russian officers seeking a constitution"],
 ["Universal male suffrage", "Voting rights for all adult men, granted by most Western states by 1914"],
 ["Abolitionist movement", "Movement to end the slave trade and slavery, strongest in Britain"],
 ["Quakers", "Religious group among the first to condemn slavery as a sin"],
 ["Great Jamaica Revolt", "1831 to 1832 revolt of about 60,000 enslaved people that pushed Britain to abolish slavery"],
 ["Freetown", "Settlement in Sierra Leone where the British navy freed captives from slave ships"],
 ["Osei Bonsu", "Asante king who questioned why Britain stopped buying slaves"],
 ["Emancipation of the serfs", "Russia's 1861 decree freeing serfs, who received land but owed redemption payments"],
 ["Sharecropping", "Dependent labor system in the U.S. South that left freed people poor and in debt"],
 ["Indentured servants", "Contract workers, many from India and China, who replaced slaves on plantations"],
 ["Redemption dues", "Payments Russia's freed serfs owed for their land"],
 ["Nationalism", "The idea that humanity is divided into nations, each deserving its own state"],
 ["Levée en masse", "France's 1793 mass draft that mobilized the whole nation for war"],
 ["Unification of Italy and Germany", "New nation-states created in 1870 and 1871"],
 ["Zionism", "Movement seeking a Jewish homeland in Palestine"],
 ["Civic nationalism", "Nationalism tied to territory and ideals that let newcomers assimilate"],
 ["Racial nationalism", "Nationalism based on supposed common ancestry that excluded groups like Jews"],
 ["Egypt for the Egyptians", "1870s Egyptian nationalist movement against British and French interference"],
 ["Indian National Congress", "Organization founded in 1885 that expressed the idea of an Indian nation"],
 ["Feminism", "Movement challenging women's subordination to men"],
 ["Mary Wollstonecraft", "English author of A Vindication of the Rights of Woman"],
 ["Vindication of the Rights of Woman", "Wollstonecraft's book, one of the earliest feminist works"],
 ["Seneca Falls Convention", "1848 Women's Rights Convention in New York, the first organized feminist gathering"],
 ["Elizabeth Cady Stanton", "Drafted the Seneca Falls declaration that \"all men and women are created equal\""],
 ["Suffrage", "The right to vote"],
 ["Maternal feminism", "Feminism that based women's rights on their role as mothers"],
 ["Women's Social and Political Union", "British suffrage group that used violent tactics"],
 ["Florence Nightingale", "Professionalized nursing in Britain"],
 ["Jane Addams", "Pioneered social work in the United States"],
 ["A Doll's House", "Ibsen's 1879 play whose heroine leaves her husband and children"],
 ["Huda Sharawi", "Founder of Egypt's first feminist organization, who cast off her veil in 1923"],
 ["Kartini", "Javanese woman (1879 to 1904) who became a pioneer of feminism and nationalism in Indonesia"],
 ["Edmund Burke", "British statesman who criticized the French Revolution's abstract rights and favored gradual reform"],
]

# Matching game sets. Each pair must be one-to-one within its set.
# A set with "terms": True is built from TERMS at play time instead of listing pairs.
MATCH = [
 {"id": "people", "title": "People", "left": "Person", "right": "Known for", "pairs": [
  ["John Locke", "Government as a social contract with the people"],
  ["Louis XVI", "Called the Estates General and was executed"],
  ["Robespierre", "Led the Terror through the Committee of Public Safety"],
  ["Olympe de Gouges", "Demanded equal rights for French women"],
  ["Napoleon Bonaparte", "Kept equality, ended liberty, conquered Europe"],
  ["Toussaint Louverture", "Former slave who led the Haitian Revolution"],
  ["Jean-Jacques Dessalines", "Declared independence as Haiti's first leader"],
  ["Tupac Amaru", "Led a Native revolt in Peru, claiming Inca descent"],
  ["Miguel Hidalgo", "Priest who led a Mexican peasant uprising"],
  ["Simón Bolívar", "Independence leader who failed to unite South America"],
  ["Osei Bonsu", "Asante king who questioned Britain's abolition"],
  ["Mary Wollstonecraft", "Wrote A Vindication of the Rights of Woman"],
  ["Elizabeth Cady Stanton", "Drafted the Seneca Falls declaration"],
  ["Kartini", "Javanese pioneer of girls' education"],
  ["Edmund Burke", "Conservative critic of the French Revolution"],
  ["Pugachev", "Cossack who led a peasant revolt in Russia"],
  ["Huda Sharawi", "Egyptian feminist who publicly cast off her veil"],
  ["Florence Nightingale", "Professionalized nursing in Britain"],
 ]},
 {"id": "groups", "title": "Groups", "left": "Group", "right": "Who they were", "pairs": [
  ["Third Estate", "Commoners, about 98 percent of the French"],
  ["National Assembly", "Body that claimed the sole right to make France's laws"],
  ["Committee of Public Safety", "Revolutionary body that ran the Terror"],
  ["Loyalists", "Colonists who stayed loyal to Britain"],
  ["Grands blancs", "Rich white planters and merchants in Saint Domingue"],
  ["Petits blancs", "Poor whites in Saint Domingue"],
  ["Gens de couleur libres", "Free people of color in Saint Domingue"],
  ["Creoles", "Native-born elites of European descent in Spanish America"],
  ["Peninsulares", "Whites born in Spain at the top of colonial society"],
  ["Quakers", "Religious group among the first to condemn slavery"],
  ["Abolitionists", "Campaigners to end the slave trade and slavery"],
  ["Decembrists", "Russian army officers who sought a constitution"],
  ["Women's Social and Political Union", "British suffragists who used violent tactics"],
  ["Indian National Congress", "Organization voicing the idea of an Indian nation"],
 ]},
 {"id": "ideas", "title": "Ideas and documents", "left": "Idea or document", "right": "What it means", "pairs": [
  ["Popular sovereignty", "The authority to govern comes from the people"],
  ["Social contract", "Government lasts only while it serves the people"],
  ["Declaration of the Rights of Man and Citizen", "Men are born and remain free and equal in rights"],
  ["Declaration of Independence", "Proclaimed the colonists' right to revolution"],
  ["A Vindication of the Rights of Woman", "Wollstonecraft's early feminist book"],
  ["Nativism", "Calling everyone born in the Americas an Americano"],
  ["Levée en masse", "France's draft of the whole nation for war"],
  ["Civic nationalism", "A nation defined by territory and shared ideals"],
  ["Racial nationalism", "A nation defined by supposed common ancestry"],
  ["Maternal feminism", "Women's rights based on their role as mothers"],
  ["Sharecropping", "Dependent farm labor that replaced slavery in the U.S. South"],
  ["Indentured servitude", "Contract labor from Asia that replaced slaves on plantations"],
  ["\"Remember Haiti\"", "White elites' warning against revolt from below"],
  ["Independence debt", "Payment France forced on Haiti for lost \"property\""],
  ["Zionism", "Movement for a Jewish homeland in Palestine"],
 ]},
 {"id": "places", "title": "Places", "left": "Place", "right": "What happened there", "pairs": [
  ["Saint Domingue", "French sugar colony that became Haiti"],
  ["The Bastille", "Paris prison stormed by revolutionary crowds"],
  ["Versailles", "Palace where Parisian women marched for bread"],
  ["Egypt", "Invaded by Napoleon, which sparked later reforms"],
  ["Freetown", "Where the British navy freed captives from slave ships"],
  ["Jamaica", "Site of the revolt that pushed Britain to abolish slavery"],
  ["Brazil", "Last country in the Americas to end slavery"],
  ["Mexico", "Where Hidalgo and Morelos led a peasant uprising"],
  ["Louisiana", "Territory Napoleon sold after his defeat in Haiti"],
  ["Seneca Falls", "Where the first women's rights convention met"],
  ["New Zealand", "First country to give all women the vote"],
  ["Java", "Kartini's home in the Dutch East Indies"],
 ]},
 {"id": "terms", "title": "Key terms", "left": "Term", "right": "Definition", "terms": True},
]
