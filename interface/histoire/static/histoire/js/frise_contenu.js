/* =====================================================================
   LA FRISE DE L'IA — CONTENU ÉDITABLE (version TD en anglais)
   ---------------------------------------------------------------------
   Tout ce qui s'affiche se règle dans les 4 blocs ci-dessous :
     1. REGLAGES  : nombre de cartes, durée, pénalité, décompte
     2. TEXTES    : tous les textes des écrans (choix du thème, jeu, résultats)
     3. THEMES    : les thématiques (nom, description, couleurs)
     4. CARTES    : le contenu des cartes (une carte = un bloc { ... })

   Règles à respecter :
     - Garder les guillemets "..." et les virgules en fin de ligne.
     - Dans les textes, {n}, {titre}, {temps}... sont remplacés par le jeu :
       ne pas les supprimer.
     - Pour AJOUTER une carte : copier un bloc de CARTES, le coller dans la
       bonne thématique et changer son contenu. L'idéal est 10 à 12 cartes par
       thématique, avec au moins 6 années différentes (le jeu tire 6 cartes
       d'années toutes différentes).
     - Le champ "theme" doit valoir une des clés de THEMES : biz, tech, bia, env.
       ⚠ Ajouter ou renommer une thématique : mettre aussi à jour THEMES dans
       histoire/models.py (le serveur refuse les scores d'un thème inconnu).
     - Changer dureeSecondes : mettre aussi à jour DUREE_MAX_MS dans
       histoire/models.py.
   ===================================================================== */

/* ---------- 1. REGLAGES ---------- */
const REGLAGES = {
  nbCartes: 6,            // cartes tirées à chaque partie
  dureeSecondes: 240,     // durée maximale : 240 = 4 minutes
  penaliteSecondes: 30,   // pénalité par erreur
  decompte: 3,            // décompte avant le début (secondes)
};

/* ---------- 2. TEXTES (écrans, boutons, messages) ---------- */
const TEXTES = {

  /* Général */
  formatDuree: "{m} min {s} s",

  /* Écran 1 : choix de la thématique */
  accueilAccroche: "Put the history of AI back in order!",
  accueilRegles: ["{n} cards", "{minutes} minutes", "+{penalite} s per mistake"],
  selectionTitre: "Choose a theme",
  selectionRecord: "Record: {temps} · {nom}",
  selectionSansRecord: "No record yet",

  /* Écran 2 : le jeu */
  decompteTitre: "Get ready…",
  jeuRegion: "Game in progress",
  jeuTempsRestant: "Time left",
  jeuErreurs: "Mistakes",
  jeuPlacees: "Placed",
  jeuAbandonner: "Give up",
  jeuTitreMain: "Your cards",
  jeuAide: "Drag each card onto its date",
  jeuAideSelection: "Now click on the right date",
  jeuAideFin: "All cards are placed!",
  jeuTitreFrise: "The timeline",
  jeuLireVerso: "Learn more",
  jeuDeposer: "Drop here",
  jeuPenaliteFlash: "+{n} s",
  versoDateInconnue: "????",
  versoDateAria: "Date to find",
  fermer: "Close",

  /* Écran 3 : résultats et classement */
  resTitreVictoire: "Well done, timeline complete!",
  resTitreDefaite: "Time’s up!",
  resDetailSansErreur: "Without a single mistake!",
  resDetailErreurs: "including {pen} s of penalty ({n} mistake(s))",
  resScoreDefaite: "{ok} of {n} cards placed",
  resDetailDefaite: "Try again!",
  resPseudo: "Your nickname",
  pseudoDefaut: "Anonymous",
  resEnregistrer: "Save my score",
  resEnregistre: "Well done {nom}: rank {rang} of {total}!",
  resEnregistrePremier: "Well done {nom}: new record!",
  resErreurEnregistrement: "The score could not be saved.",
  resClassement: "Leaderboard",
  classementErreurs: "{n} err.",
  classementVide: "No scores yet: be the first!",
  resRejouer: "Play again",
  resAutre: "Change theme",
  resCartes: "Cards from this game",

  /* Crédits (licence CC BY-NC : à conserver) */
  piedCredit: "Game designed as part of the AugmentIA chair and the MIAI Cluster.",
  piedAuteurs: "Authors of the original game: Didier Schwab, Diandra Fabre, Grégory Rojas, Anne-Lise Boute. Licence CC BY-NC 4.0.",

  /* Annonces pour lecteurs d’écran et libellés d’accessibilité */
  annonceDepart: "Go! You have {minutes} minutes.",
  annonceReste: "{temps} left",
  annonceChoisir: "Choose a card first.",
  annonceBonne: "Right date: {annee}.",
  annonceMauvaise: "Wrong date. {n}-second penalty.",
  annonceVictoire: "Well done! Time: {temps}",
  ariaCarte: "Card: {titre}, {theme}",
  ariaLireVerso: "Learn more: {titre}",
  ariaDeposer: "Drop the selected card on the year {annee}",
};

/* ---------- 3. THEMES ---------- */
const THEMES = {
  biz: {
    nom: "Business",
    description: "Acquisitions, funding rounds, alliances and lawsuits: how AI became an industry.",
    couleurFond: "#F6E0C9",   // fond des cartes
    couleurTexte: "#8A4108",  // titres et étiquettes
  },
  tech: {
    nom: "Technology",
    description: "From the first calculating machines to neural networks and Transformers.",
    couleurFond: "#D9E6F2",   // fond des cartes
    couleurTexte: "#1D4E89",  // titres et étiquettes
  },
  bia: {
    nom: "Bias",
    description: "When algorithms reproduce or amplify discrimination.",
    couleurFond: "#CFEBE6",   // fond des cartes
    couleurTexte: "#0E6460",  // titres et étiquettes
  },
  env: {
    nom: "Environment",
    description: "Energy, carbon, water, e-waste: the footprint of AI.",
    couleurFond: "#DCEAD0",   // fond des cartes
    couleurTexte: "#3B6A1E",  // titres et étiquettes
  },
};

/* ---------- 4. CARTES ---------- */
const CARTES = [

  /* ===== BUSINESS ===== */
  {
    theme: "biz",
    annee: 2005,
    lieu: "Seattle, November",
    titre: "Amazon launches Mechanical Turk",
    texte: "Amazon opens a marketplace where companies hand out small tasks that machines do badly – labelling images, transcribing, sorting – to thousands of people, the “turkers”. Often paid a few cents per task, this work produces the data that AI systems are trained on. The name refers to the 1770 “Mechanical Turk”, a fake chess-playing automaton with a human player hidden inside.",
  },
  {
    theme: "biz",
    annee: 2014,
    lieu: "London, January",
    titre: "Google buys DeepMind",
    texte: "Founded in London in 2010 by Demis Hassabis, Shane Legg and Mustafa Suleyman, DeepMind has almost no product, but outstanding researchers. Google acquires it for a sum the press puts at over 500 million dollars. Big tech companies start buying AI labs, sometimes before they even have a product.",
  },
  {
    theme: "biz",
    annee: 2015,
    lieu: "San Francisco, December",
    titre: "OpenAI is founded",
    texte: "OpenAI is announced as a non-profit research organisation backed by Sam Altman, Elon Musk, Greg Brockman, Ilya Sutskever and others, with over a billion dollars in pledges. Its mission: build AI that benefits all of humanity. It will change its structure in 2019 to be able to raise far larger sums.",
  },
  {
    theme: "biz",
    annee: 2019,
    lieu: "Seattle, 22 July",
    titre: "Microsoft bets a billion on OpenAI",
    texte: "A few months after creating a “capped-profit” arm, OpenAI announces a 1-billion-dollar investment from Microsoft. Under the deal, OpenAI’s compute runs on the Azure cloud and Microsoft becomes its preferred partner. The partnership will be extended several times, with billions more.",
  },
  {
    theme: "biz",
    annee: 2020,
    lieu: "OpenAI, June",
    titre: "GPT-3: AI sold as a service",
    texte: "OpenAI does not release GPT-3: in June 2020 it opens it through a paid application programming interface (API) so that companies can build the model into their products. In September, Microsoft obtains an exclusive licence on the model itself. Pay-per-use access becomes one of the main business models of AI.",
  },
  {
    theme: "biz",
    annee: 2021,
    lieu: "GitHub, June",
    titre: "GitHub Copilot, the coding assistant",
    texte: "GitHub, owned by Microsoft, previews Copilot, an assistant that autocompletes developers’ code, based on an OpenAI model trained largely on public code. Paid from 2022, it is one of the first generative-AI products sold by subscription to millions of professionals. It also sparks legal debates over the licences of the code it was trained on.",
  },
  {
    theme: "biz",
    annee: 2023,
    lieu: "Paris, June",
    titre: "Mistral AI raises €105 million",
    texte: "Founded in April 2023 by Arthur Mensch, Guillaume Lample and Timothée Lacroix, Mistral AI raises €105 million in seed funding just four weeks after its creation: a European record for a start-up. The company promises open, high-performance models so that Europe does not depend solely on American players.",
  },
  {
    theme: "biz",
    annee: 2023,
    lieu: "New York, 27 December",
    titre: "The New York Times sues OpenAI and Microsoft",
    texte: "The newspaper takes the two companies to court, accusing them of copying millions of its articles to train their models without permission or payment, and claims damages. The case opens a legal front: should media, authors and artists be paid when their work is used to train AI?",
  },
  {
    theme: "biz",
    annee: 2024,
    lieu: "California, February",
    titre: "Reddit sells its data to Google",
    texte: "Reddit signs a deal giving Google access to its conversations to train AI; according to the press, it is worth about 60 million dollars a year. After media and publishers, discussion platforms discover that their data has become a resource to sell – even though it was written by their users.",
  },
  {
    theme: "biz",
    annee: 2024,
    lieu: "Wall Street, 18 June",
    titre: "Nvidia, the world’s most valuable company",
    texte: "Maker of the graphics chips (GPUs) needed to train AI, Nvidia passes 3,000 billion dollars in market capitalisation and becomes, on 18 June, the world’s most valuable listed company. In the AI gold rush, those selling the shovels get rich: compute hardware is the bottleneck of the whole industry.",
  },
  {
    theme: "biz",
    annee: 2025,
    lieu: "United States, 21 January",
    titre: "Stargate: 500 billion dollars for AI",
    texte: "At the White House, OpenAI, SoftBank and Oracle announce Stargate, an AI infrastructure (data centre) project that could reach 500 billion dollars over four years, with 100 billion committed immediately. AI had never attracted investment on this scale, which revives questions about energy supply and profitability.",
  },
  {
    theme: "biz",
    annee: 2025,
    lieu: "California, September",
    titre: "Anthropic agrees to pay authors 1.5 billion dollars",
    texte: "Writers had accused Anthropic of training its models on books downloaded from pirate libraries. The company agrees to a 1.5-billion-dollar settlement, about 3,000 dollars per book for some 500,000 works: one of the largest copyright settlements in US history, setting a precedent for the whole industry.",
  },

  /* ===== TECHNOLOGY ===== */
  {
    theme: "tech",
    annee: 1642,
    lieu: "Rouen",
    titre: "The Pascaline",
    texte: "To help his father, a tax official in Normandy, the young Blaise Pascal designs a geared machine that adds and subtracts. It is one of the very first calculators: a mental operation is delegated to a mechanism. Pascal wrote that his machine “produces effects closer to thought than anything animals do”… without, however, having any will of its own.",
  },
  {
    theme: "tech",
    annee: 1943,
    lieu: "Chicago",
    titre: "McCulloch and Pitts’ formal neuron",
    texte: "Warren McCulloch and Walter Pitts, a self-taught 20-year-old logician, model the neuron as a threshold unit that “fires” when it receives enough input. By connecting such neurons, any logical operation can be built. This is the ancestor of the artificial neural networks behind today’s AI… even though a real neuron is far more complex.",
  },
  {
    theme: "tech",
    annee: 1950,
    lieu: "Mind journal, October",
    titre: "The Turing test",
    texte: "Rather than defining thought, Turing proposes a test: if a judge chatting in writing cannot tell the machine from a human, why not say it thinks? He predicts that by around 2000 machines will often fool the judges. In 2025, a study reports that GPT-4.5, asked to play a persona, was judged human in 73% of cases.",
  },
  {
    theme: "tech",
    annee: 1956,
    lieu: "Dartmouth College, summer",
    titre: "The Dartmouth workshop",
    texte: "John McCarthy, Marvin Minsky, Claude Shannon and Nathaniel Rochester claim that every aspect of intelligence can in principle be described so precisely that a machine can simulate it. They hope to make significant progress… in a single summer, with about ten researchers, all men. The term McCarthy chose, “artificial intelligence”, sticks despite criticism.",
  },
  {
    theme: "tech",
    annee: 1958,
    lieu: "Washington, July",
    titre: "The Perceptron",
    texte: "Instead of following hand-written rules, Frank Rosenblatt’s Perceptron adjusts the weights of its artificial neurons from examples. The press gets carried away: machines that will walk, talk and be conscious of themselves! In 1969, Minsky and Papert prove its limits (a single layer cannot learn XOR); interest in neural networks collapses for a long time.",
  },
  {
    theme: "tech",
    annee: 1972,
    lieu: "Marseille-Luminy",
    titre: "Prolog and symbolic AI",
    texte: "With Philippe Roussel, Alain Colmerauer designs Prolog (PROgrammation en LOGique): you state facts and rules, and the machine derives their consequences. Symbolic AI takes off: in the 1980s, “expert systems” encoding specialists’ knowledge spread through industry. Costly and rigid, they disappoint: a new “AI winter” follows.",
  },
  {
    theme: "tech",
    annee: 1989,
    lieu: "Bell Labs, New Jersey",
    titre: "Yann LeCun’s convolutional networks",
    texte: "Frenchman Yann LeCun trains a “convolutional” neural network, inspired by the visual cortex, using gradient backpropagation (popularised in 1986). By the late 1990s its descendants read a large share of cheques in the United States. Long neglected, the approach triumphs in 2012. LeCun shares the Turing Award with Geoffrey Hinton and Yoshua Bengio.",
  },
  {
    theme: "tech",
    annee: 1997,
    lieu: "New York, 11 May",
    titre: "Deep Blue vs Kasparov",
    texte: "Beaten the year before, Deep Blue wins the rematch 3.5 to 2.5. Its strength: evaluating about 200 million positions per second with dedicated chips, guided by knowledge tuned with grandmasters. It does not “understand” chess: it searches. Kasparov even suspects human help. The symbol is striking: a machine beats a human on intellectual ground.",
  },
  {
    theme: "tech",
    annee: 2012,
    lieu: "University of Toronto",
    titre: "AlexNet, the deep-learning breakthrough",
    texte: "Designed by Alex Krizhevsky, Ilya Sutskever and Geoffrey Hinton, AlexNet reaches a 15% error rate, against 26% for the runner-up. Three ingredients: a deep network, gaming graphics cards (GPUs) and ImageNet, 14 million images collected by Fei-Fei Li’s team and labelled by tens of thousands of crowd workers. Deep learning takes off.",
  },
  {
    theme: "tech",
    annee: 2017,
    lieu: "Google, June",
    titre: "The Transformer",
    texte: "To process a word, this new neural-network architecture weighs the relevance of every other word in the text, in parallel: the “attention” mechanism. Designed for translation, it turns out to be universal: text, images, sound, code… It is the “T” in GPT. Almost all large language models descend from it, and most of its authors have since founded start-ups.",
  },
  {
    theme: "tech",
    annee: 2024,
    lieu: "Stockholm, 8 and 9 October",
    titre: "AI wins Nobel Prizes",
    texte: "The Nobel Prize in Physics goes to John Hopfield and Geoffrey Hinton for foundational work on artificial neural networks. The next day, the Chemistry prize rewards Demis Hassabis and John Jumper (Google DeepMind) for AlphaFold, an AI that predicts the 3D structure of proteins, a 50-year-old challenge. Hinton uses the occasion to warn about the risks of AI.",
  },

  /* ===== BIAS ===== */
  {
    theme: "bia",
    annee: 1988,
    lieu: "London",
    titre: "St George’s admissions software",
    texte: "From 1982, the medical school hands the first screening of applications to a program that reproduces 90–95% of its panel’s decisions… prejudices included: it scores women and applicants with non-European names lower. Two lecturers alert the Commission for Racial Equality in late 1986. Its 1988 report finds discrimination: around sixty applicants a year were denied an interview.",
  },
  {
    theme: "bia",
    annee: 2015,
    lieu: "United States, June",
    titre: "The Google Photos error",
    texte: "Developer Jacky Alciné discovers that automatic tagging has filed photos of himself and a friend, both Black, under the label “gorillas”. Google apologises immediately. Three years later, an investigation reveals that its “fix” mostly consisted of removing the labels “gorilla”, “chimpanzee” and “monkey”: a sign that the underlying problem had not been solved.",
  },
  {
    theme: "bia",
    annee: 2016,
    lieu: "ProPublica, May",
    titre: "COMPAS and “predictive justice”",
    texte: "COMPAS gives each defendant a recidivism risk score, consulted by judges. ProPublica analyses 7,000 cases in Florida: among people who did not reoffend, Black defendants were almost twice as likely as white ones to be labelled “high risk”. The vendor disputes this. The debate reveals several mathematical definitions of fairness that cannot all be satisfied at once.",
  },
  {
    theme: "bia",
    annee: 2018,
    lieu: "MIT, February",
    titre: "The “Gender Shades” study",
    texte: "Joy Buolamwini and Timnit Gebru test IBM, Microsoft and Face++ software that guesses gender from a photo. Error rates: under 1% for lighter-skinned men, up to 35% for darker-skinned women. The cause: unrepresentative training data. In 2020, IBM, Amazon and Microsoft stop or suspend sales of facial recognition to US police.",
  },
  {
    theme: "bia",
    annee: 2018,
    lieu: "Reuters, October",
    titre: "Amazon’s recruiting tool",
    texte: "Since 2014, Amazon had been testing a tool rating CVs from one to five stars, trained on ten years of applications, mostly from men. The model learned that men were preferable: it penalised CVs containing the word “women’s”, as in “women’s chess club captain”, and graduates of two women’s colleges. Despite fixes, Amazon drops the project.",
  },
  {
    theme: "bia",
    annee: 2019,
    lieu: "Science journal, October",
    titre: "The hidden bias of a healthcare algorithm",
    texte: "To identify patients needing extra care, the algorithm predicts… their future healthcare costs. But at equal need, less is spent on Black patients, who have poorer access to care: they must be sicker to be selected. By changing the target variable, the share of Black patients referred would rise from 18% to 47%. A lesson in choosing the right proxy.",
  },
  {
    theme: "bia",
    annee: 2020,
    lieu: "Detroit, January",
    titre: "Robert Williams, wrongly arrested",
    texte: "Detroit police run a blurry image of a watch thief through facial-recognition software. It points to Robert Williams, arrested outside his home in front of his daughters and held for about thirty hours: the first known wrongful arrest caused by this technology in the US. In 2024, Detroit commits to never arresting anyone on the basis of a match alone.",
  },
  {
    theme: "bia",
    annee: 2020,
    lieu: "England, August",
    titre: "The A-level scandal",
    texte: "With exams cancelled because of Covid-19, A-level grades (the university-entrance exams) are computed by an algorithm that takes into account each school’s past results. Almost 40% of teacher-predicted grades are downgraded, especially in disadvantaged state schools. Faced with students’ anger, the government backs down within four days.",
  },
  {
    theme: "bia",
    annee: 2020,
    lieu: "Bologna, 31 December",
    titre: "Frank, Deliveroo’s algorithm",
    texte: "The “Frank” algorithm rated each rider on reliability and participation: the best-rated chose their time slots first. But it penalised every absence, without distinguishing a strike or illness from a less serious reason. Brought by trade unions, the case ends with Deliveroo ordered to pay €50,000; the company says the algorithm is no longer used. A first in Europe.",
  },
  {
    theme: "bia",
    annee: 2023,
    lieu: "France, 27 November",
    titre: "The French family-benefits risk score",
    texte: "To target its fraud checks, the CNAF (French family-benefits agency) computes over 13 million risk scores every month. By analysing the code of older versions, La Quadrature du Net shows that the score rises with precariousness (minimum income, “deprived” neighbourhood…). In 2024, fifteen organisations take the case to the Conseil d’État. In the Netherlands, a similar scandal brought down the government in 2021.",
  },
  {
    theme: "bia",
    annee: 2024,
    lieu: "Google, February",
    titre: "Gemini’s images",
    texte: "To avoid depicting only white men, Gemini had been tuned to diversify the people it draws. Result: 1943 German soldiers or US Founding Fathers of varied origins – historically wrong. Facing an outcry, Google suspends image generation of people and admits unacceptable errors. Correcting a bias without considering context can create another one.",
  },
  {
    theme: "bia",
    annee: 2024,
    lieu: "Nature journal, 28 August",
    titre: "The hidden prejudices of language models",
    texte: "Researchers give models such as GPT-4 the same statements in Standard American English or African American English. Without ethnicity ever being mentioned, the models associate the latter with less prestigious jobs and, in fictional trials, convict its speakers more often. Yet their explicit answers are anti-racist: training to “answer well” masks the stereotypes without erasing them.",
  },

  /* ===== ENVIRONMENT ===== */
  {
    theme: "env",
    annee: 1922,
    lieu: "Published in Cambridge (UK)",
    titre: "Richardson’s forecast factory",
    texte: "An ambulance driver in Champagne during the First World War, Lewis Fry Richardson solves the equations of the atmosphere by hand. His forecast, published in 1922, is wrong, but his numerical method is right. He dreams of a “forecast factory” of 64,000 human computers. In 1950, ENIAC produces the first numerical forecast; today, AI models forecast ten days ahead in a minute.",
  },
  {
    theme: "env",
    annee: 1972,
    lieu: "MIT, for the Club of Rome",
    titre: "“The Limits to Growth”",
    texte: "Commissioned by the Club of Rome, the report by Donella and Dennis Meadows simulates on a computer the evolution of population, production and resources. If nothing changes, the World3 system-dynamics model predicts a sharp decline during the 21st century. Heavily criticised on release and translated into some thirty languages, it is still regularly compared with real data.",
  },
  {
    theme: "env",
    annee: 2016,
    lieu: "Google DeepMind, 20 July",
    titre: "AI cools data centres",
    texte: "Servers get hot, and cooling weighs heavily on the electricity bill. DeepMind’s system learns from thousands of sensors and recommends settings for pumps and fans: the energy used for cooling drops by up to 40%. Since 2018, the AI directly controls these settings at several sites. Open question: do such gains offset the growth in usage (rebound effect)?",
  },
  {
    theme: "env",
    annee: 2019,
    lieu: "University of Massachusetts, June",
    titre: "The carbon cost of language models",
    texte: "Emma Strubell and colleagues measure the energy needed to train natural-language-processing models. In the most extreme case (with neural architecture search), the footprint reaches 284 tonnes of CO₂. The figure is debated, but the alarm is raised in the research community. Since then the issue has changed scale: no longer a single model, but billions of queries every day.",
  },
  {
    theme: "env",
    annee: 2022,
    lieu: "IDRIS (CNRS), 3 November",
    titre: "BLOOM’s carbon footprint",
    texte: "Built by the BigScience collective of about a thousand researchers, BLOOM is trained on the French public supercomputer Jean Zay. The study by Sasha Luccioni, Sylvain Viguier and Anne-Laure Ligozat estimates its footprint at about 25 tonnes of CO₂ for electricity, twice that including hardware manufacturing and idle power. Thanks to low-carbon electricity, that is far less than estimates for GPT-3.",
  },
  {
    theme: "env",
    annee: 2023,
    lieu: "Science journal, 14 November",
    titre: "GraphCast, weather by AI",
    texte: "Trained on nearly 40 years of weather reanalysis data, GraphCast (Google DeepMind) computes a ten-day forecast in under a minute on a single accelerator, whereas physical models need hours of supercomputer time. It beats the European reference on 90% of the metrics tested. In 2025, the European Centre (ECMWF) puts its own AI model into operation, still fed by data from physical models.",
  },
  {
    theme: "env",
    annee: 2024,
    lieu: "Annual report, 2 July",
    titre: "Google’s emissions soar",
    texte: "Google reports 14.3 million tonnes of CO₂ equivalent emitted in 2023: 48% more than in 2019 and 13% more than in 2022. The reasons, according to the company: energy consumed by its data centres and supply-chain emissions; the rise of AI makes its 2030 climate goal harder to reach. Microsoft, for its part, reports a 29% increase since 2020.",
  },
  {
    theme: "env",
    annee: 2024,
    lieu: "Pennsylvania, 20 September",
    titre: "AI revives… nuclear power",
    texte: "Shut down in 2019, this Three Mile Island reactor, next to the one that melted down in 1979, is to restart to supply Microsoft with low-carbon electricity for 20 years. Google and Amazon also sign nuclear deals. According to the International Energy Agency, data centres used about 1.5% of the world’s electricity in 2024, a figure that could more than double by 2030.",
  },
  {
    theme: "env",
    annee: 2024,
    lieu: "Nature Computational Science, late October",
    titre: "The e-waste of AI",
    texte: "Servers, GPUs, memory: AI hardware is replaced at a frantic pace by more powerful chips. According to the study, the waste accumulated by 2030 could reach 1.2 to 5 million tonnes, rich in precious metals and toxic substances. Extending equipment lifetime and reusing components would avoid a large part of it.",
  },
  {
    theme: "env",
    annee: 2025,
    lieu: "Paris, 22 July",
    titre: "The life-cycle assessment of Mistral Large 2",
    texte: "With Carbone 4 and ADEME (the French environment agency), Mistral AI publishes what it presents as the first full life-cycle assessment of an AI model. As of January 2025: about 20,400 tonnes of CO₂ equivalent and 281,000 m³ of water for Mistral Large 2. A 400-token answer from its assistant Le Chat represents 1.14 g of CO₂e and 45 mL of water. Small per query… large at the scale of billions of queries.",
  },
];
