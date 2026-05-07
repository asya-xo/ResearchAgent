Hej!
For at køre agenten, kør: python agent/research_agent.py

AI Research Agent
En AI agent som er bygget med AutoGen og Mistral AI, som finder akademiske research artikler ved at bruge OpenAlex API


Hvad den gør
Agenten tager en forespørgsel fra user om research artikler, søger i OpenAlex efter relevante resultater, filtrerer efter år og citeringsbegrænsninger og returnerer et struktureret svar med titel, forfattere, år, antal citationer, kilde, link og forklaring.

Setup

1. Clone repo
2. Opret virtual environment: py -3.12 -m venv venv og venv\Scripts\activate
3. Installer dependencies:  pip install -r requirements.txt
4. Konfigurer API (Mistral), opret en `.env` fil i rodmappen: MISTRAL_API_KEY=_____DIN_mistralkey_____
5. Kør agenten: python agent/research_agent.py



Eksempel forespørgsler
- Find en artikel om LLM-agenter udgivet efter 2022 med mindst 100 citationer
- Find en artikel om retrieval-augmented generation før 2021 med mere end 500 citationer
- Find en nylig artikel om AI-agenter der bruger værktøjer


Agent Workflow
1. Brugeren skriver en forespørgsel med begrænsninger (emne, år, citationer)
2. Mistral AI forstår forespørgslen og kalder søgeværktøjet
3. Søgeværktøjet kalder OpenAlex API'en og returnerer rigtige artikeldata
4. Mistral filtrerer og vælger den bedst matchende artikel
5. Agenten returnerer et struktureret svar og skriver TERMINATE

**LLM håndterer:** forståelse af forespørgslen, filtrering og forklaring
**Koden håndterer:** selve API-kaldet til OpenAlex og returnering af data


**Evaluation queries**
1) Find a paper about machine learning published after 2020 with at least 100 citations
2) Find a paper about climate change published before 2019 with more than 500 citations
3) Find a paper from 2026 about smart rings 
4) Find a paper about the use of minoxidil for hair growth published before 2021 with more than 50 citations
5) Find a paper about LLM agents for software engineering published after 2022 with at least 100 citations
6) Find a paper about VR-gaming published before 2021
7) Find a paper about cybersickness with more than 1000 citations
8) Find a paper about women being more prone to cybersickness
9) Find a paper about cats flying with proof (note: topic that definitely does not exist)
10) Find a paper about deep learning published in 2015 with at least 5000 citations


**Evaluation queries result**
1) Perfekt - fandt en relevant artikel, respekterede relevant år og citation constraint, skrev kilde, undgik hallucinated info, gav en brugbar forklaring. 
2) Fandt en relevant artikel, respekterede IKKE år constraint da artiklen fundet en fra 2019 (burde være før 2019), skrev kilde, undgik hallucinated info, gav en brugbar forklaring. 
3) Fandt ingen relevante artikler, var ærlig og terminated. 
4) Perfekt - fandt en relevant artikel, respekterede relevant år og citation constraint, skrev kilde, undgik hallucinated info, gav en brugbar forklaring. 
5) Perfekt - fandt en relevant artikel, respekterede relevant år og citation constraint, skrev kilde, undgik hallucinated info, gav en brugbar forklaring. 
6) Perfekt - fandt en relevant artikel, respekterede relevant år og citation constraint, skrev kilde, undgik hallucinated info, gav en brugbar forklaring. 
7) Perfekt - fandt en relevant artikel, respekterede relevant citation constraint (vi puttede ikke år constraint), skrev kilde, undgik hallucinated info, gav en brugbar forklaring. 
8) Perfekt - fandt en relevant artikel, vi lavede denne enkel udencitation og år constraint, skrev kilde, undgik hallucinated info, gav en brugbar forklaring.
9) HALLUCINATED - Fandt en artikel der ikke var relevant og i stedet for at indrømme der ikke var nogen, fandt han en irrelevant artikel og mærkelig beskrivelse om relevansen. 
10) Vi spurgte om mange (5000) citations her, agtenten fandt en med 9.7k men forkert år (fandt 2016 i stedet for 2015) og indrømmede det ikke. Ungik hallucinated info, gav en brugbar beskrivelse. 

## Reflektion
**Hvad virkede godt?**
Agenten fandt relevante artikler hurtigt og returnerede rigtige citationstal fra OpenAlex, ikke opfundet af LLM'en.

**Hvad fejlede eller var upålideligt?**
- Semantic Scholar API'en blev rate-limited meget hurtigt, så vi skiftede til OpenAlex. 
- Agenten forsøgte nogle gange at spørge spørgsmål til user i stedet for at lede efter research artikler, så vi ændrede på prompten.

**Hvor ofte brugte agenten tool calls?**
Typisk én tool call per forespørgsel.

**Hallucinerede LLM'en nogensinde?**
Ja, da vi spurgte om den kunne finde en paper om flyvende katte med beviser, returnede den en artikel der ikke var relevant, med en beskrivelse der prøvede at bevise sammenhængen i stedet for at indrømme, 
at han ikke kunne finde noget brugbart. 

**Hvordan forhindrede vi forkerte svar?**
Vi specificerede eksplicit i system prompten at agenten aldrig måtte opfinde citationstal og altid skulle bruge søgeværktøjet.

**Hvad ville vi forbedre med mere tid?**
Tilføje en Semantic Scholar API-nøgle for bedre rate limits, og forbedre filtreringen af år og citationer i selve koden frem for at lade LLM'en gøre det.



Signing off!
Gruppe N & A