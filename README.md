Hej!
For at køre agenten, kør: python agent/research_agent.py

# AI Research Agent
En AI agent som er bygget med AutoGen og Mistral AI, som finder akademiske research artikler ved at bruge OpenAlex API


## Hvad den gør
Agenten tager en forespørgsel fra user om research artikler, søger i OpenAlex efter relevante resultater, filtrerer efter år og citeringsbegrænsninger og returnerer et struktureret svar med titel, forfattere, år, antal citationer, kilde, link og forklaring.

## Setup

### 1. Clone repo
### 2. Opret virtual environment: py -3.12 -m venv venv og venv\Scripts\activate
### 3. Installer dependencies:  pip install -r requirements.txt
### 4. Konfigurer API (Mistral), opret en `.env` fil i rodmappen: MISTRAL_API_KEY=_____DIN_mistralkey_____
### 5. Kør agenten: python agent/research_agent.py


## Eksempel forespørgsler
- Find en artikel om LLM-agenter udgivet efter 2022 med mindst 100 citationer
- Find en artikel om retrieval-augmented generation før 2021 med mere end 500 citationer
- Find en nylig artikel om AI-agenter der bruger værktøjer


## Agent Workflow
1. Brugeren skriver en forespørgsel med begrænsninger (emne, år, citationer)
2. Mistral AI forstår forespørgslen og kalder søgeværktøjet
3. Søgeværktøjet kalder OpenAlex API'en og returnerer rigtige artikeldata
4. Mistral filtrerer og vælger den bedst matchende artikel
5. Agenten returnerer et struktureret svar og skriver TERMINATE

**LLM håndterer:** forståelse af forespørgslen, filtrering og forklaring
**Koden håndterer:** selve API-kaldet til OpenAlex og returnering af data

## Reflektion
**Hvad virkede godt?**
Agenten fandt relevante artikler hurtigt og returnerede rigtige citationstal fra OpenAlex — ikke opfundet af LLM'en.

**Hvad fejlede eller var upålideligt?**
Semantic Scholar API'en blev rate-limited meget hurtigt, så vi skiftede til OpenAlex som er mere stabil. Agenten forsøgte nogle gange at sende ekstra argumenter til søgeværktøjet som ikke understøttes.

**Hvor ofte brugte agenten tool calls?**
Typisk én tool call per forespørgsel.

**Hallucinerede LLM'en nogensinde?**
Citationstal kom altid fra OpenAlex API'en, så de var aldrig opfundet. LLM'en stod kun for forklaringen.

**Hvordan forhindrede vi forkerte svar?**
Vi specificerede eksplicit i system prompten at agenten aldrig måtte opfinde citationstal og altid skulle bruge søgeværktøjet.

**Hvad ville vi forbedre med mere tid?**
Tilføje en Semantic Scholar API-nøgle for bedre rate limits, og forbedre filtreringen af år og citationer i selve koden frem for at lade LLM'en gøre det.


Signing off!!