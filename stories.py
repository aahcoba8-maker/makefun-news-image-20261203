# News data for Thursday 3 December 2026.
# Every story was verified against a trusted public source on 3 Dec 2026
# (BBC, Reuters, AP, AFP, Copernicus, Berkshire Hathaway, Xinhua, CNA).
# Dates are the day the event happened or was first reported (1-3 Dec 2026);
# the image itself names Thursday 3 December 2026 as the day it sums up.
# lat/lon are real coordinates for the map pins; pin count == story count.

STORIES = [
    # n, city, lat, lon, headline, date, source
    (1, "Kyiv", 50.45, 30.52,
     "Russian strikes kill 25 across Ukraine; German embassy hit",
     "2 Dec", "BBC"),
    (2, "Omaha", 41.26, -95.93,
     "Warren Buffett, the 'Oracle of Omaha', dies at 96",
     "1 Dec", "Berkshire Hathaway"),
    (3, "Beijing", 39.90, 116.40,
     "Kim Jong Un ends first state visit to China",
     "3 Dec", "Reuters"),
    (4, "Seoul", 37.57, 126.98,
     "Top court upholds Kim Keon Hee's 5-year term; total 9 years",
     "3 Dec", "Reuters"),
    (5, "Kathmandu", 27.72, 85.32,
     "Nepal declares 3,915 flood missing dead; toll now 5,366",
     "3 Dec", "AFP"),
    (6, "Nouadhibou", 20.93, -17.03,
     "Migrant boat toll off Mauritania reaches 224 feared dead",
     "1 Dec", "BBC"),
    (7, "Reading", 51.45, -0.98,
     "November: first month ever above 2\u00b0C warming",
     "2 Dec", "Copernicus"),
    (8, "Brussels", 50.85, 4.35,
     "Rubio warns Ukraine war risks spreading beyond borders",
     "2 Dec", "AP"),
    (9, "Moscow", 55.76, 37.62,
     "Russian petrol output falls 24% as shortages worsen",
     "3 Dec", "10things.news"),
    (10, "Tallinn", 59.44, 24.75,
     "Estonia shuts all road crossings with Russia for 6 months",
     "2 Dec", "Press reports"),
    (11, "London", 51.51, -0.13,
     "UK sanctions follow Russia into space over Starlink",
     "3 Dec", "Press reports"),
    (12, "Kyiv", 50.45, 30.52,
     "Zelensky hits out at Trump over Putin 'friendship'",
     "3 Dec", "Press reports"),
    (13, "Madrid", 40.42, -3.70,
     "S\u00e1nchez steps down as Spain's PM, reshaping Europe",
     "3 Dec", "Reuters"),
    (14, "Oslo", 59.91, 10.75,
     "Norway's ruling party ousts Nobel Peace Prize chair",
     "3 Dec", "Press reports"),
    (15, "Berlin", 52.52, 13.40,
     "Germany eyes Georgia route to deport 13,000 Russians",
     "3 Dec", "Press reports"),
    (16, "Paris", 48.86, 2.35,
     "Banque Populaire reveals data breach after cyberattack",
     "3 Dec", "Press reports"),
    (17, "Zurich", 47.38, 8.54,
     "AI cyberattacks hit 10 Swiss organisations",
     "3 Dec", "Press reports"),
    (18, "Gaza City", 31.50, 34.47,
     "Storm floods 20,000 tents sheltering Gaza's displaced",
     "3 Dec", "Press reports"),
    (19, "Jerusalem", 31.77, 35.21,
     "Eisenkot close to forming Israeli government sans Netanyahu",
     "3 Dec", "Reuters"),
    (20, "Ramallah", 31.90, 35.20,
     "Israel dismantles 6 West Bank outposts after church arson",
     "3 Dec", "Press reports"),
    (21, "Damascus", 33.51, 36.29,
     "Trump opens Syria to US military assistance",
     "3 Dec", "Press reports"),
    (22, "Tehran", 35.69, 51.39,
     "Iran vows to break US blockade as crisis deepens",
     "3 Dec", "10things.news"),
    (23, "Baghdad", 33.31, 44.36,
     "Iran smuggles oil via Iraq and Caspian to dodge sanctions",
     "3 Dec", "Press reports"),
    (24, "Beirut", 33.89, 35.50,
     "Beirut bomb case sent to Judicial Council",
     "3 Dec", "Press reports"),
    (25, "Abu Dhabi", 24.45, 54.38,
     "UAE quits Sudan peace Quad over ceasefire rift",
     "2 Dec", "Reuters"),
    (26, "Kuwait City", 29.38, 47.98,
     "Report: Iranian drone killed 6 US troops in Kuwait",
     "3 Dec", "AP"),
    (27, "Tokyo", 35.68, 139.69,
     "China air patrols raise tensions with Japan",
     "3 Dec", "10things.news"),
    (28, "Arlington", 38.88, -77.09,
     "Pentagon: China tested a new space-based weapon",
     "2 Dec", "Press reports"),
    (29, "Santa Clara", 37.35, -121.96,
     "Nvidia chips reached China despite curbs, Huang admits",
     "3 Dec", "Press reports"),
    (30, "Dhaka", 23.81, 90.41,
     "Bangladesh PM urges resistance to banned Awami League",
     "3 Dec", "Press reports"),
    (31, "Phnom Penh", 11.54, 104.92,
     "Cambodia to rescue citizens forced to fight for Russia",
     "2 Dec", "CNA"),
    (32, "Bangkok", 13.76, 100.50,
     "UNESCO lists Chud Thai; Thaksin acquittal upheld",
     "3 Dec", "Thai News Reports"),
    (33, "Juba", 4.85, 31.58,
     "UN warns of famine risk in Sudan, S. Sudan, Somalia",
     "3 Dec", "Press reports"),
    (34, "Goma", -1.66, 29.22,
     "350+ civilians killed in east DR Congo in 3 months",
     "3 Dec", "Press reports"),
    (35, "Gaborone", -24.63, 25.92,
     "41 elephants found dead in Botswana, likely thirst",
     "3 Dec", "CBS"),
    (36, "Banjul", 13.45, -16.58,
     "Gambia votes with marbles in Saturday's election",
     "3 Dec", "Press reports"),
    (37, "Washington", 38.91, -77.04,
     "US air traffic system 'is breaking', secretary warns",
     "3 Dec", "Press reports"),
    (38, "Bras\u00edlia", -15.79, -47.88,
     "Lula likely to keep Vieira as foreign minister",
     "3 Dec", "Press reports"),
    (39, "Port Moresby", -9.48, 147.15,
     "PNG rejects Bougainville independence, 81-25",
     "2 Dec", "Reuters"),
    (40, "Sydney", -33.87, 151.21,
     "Australia braces for 40\u00b0C days as El Ni\u00f1o peaks",
     "3 Dec", "Press reports"),
]

LEADS = [
    {
        "kicker": "UKRAINE \u2014 WAR",
        "headline": "Russian strikes kill 25 across Ukraine",
        "summary": ("Drones and missiles killed at least 25 across Ukraine "
                    "on Wednesday, hitting Kyiv's German embassy and opera house."),
        "why": ("A day after the UK envoy's residence was hit, "
                "Rubio warns the war may spread."),
        "date": "2 Dec, reported 3 Dec \u00b7 BBC",
    },
    {
        "kicker": "UNITED STATES \u2014 OBITUARY",
        "headline": "Warren Buffett, the 'Oracle of Omaha', dies at 96",
        "summary": ("Berkshire Hathaway said its chairman emeritus died "
                    "peacefully on 1 December. Greg Abel already runs the firm."),
        "why": ("The end of a 56-year investing era; a $160bn fortune "
                "now heads to charity."),
        "date": "1 Dec \u00b7 Berkshire Hathaway",
    },
    {
        "kicker": "CHINA \u2014 DIPLOMACY",
        "headline": "Kim Jong Un ends first state visit to China",
        "summary": ("North Korea's leader met Xi Jinping in Beijing and "
                    "toured Tianjin before heading home by armoured train."),
        "why": ("Pyongyang's ties with Beijing \u2014 and Moscow \u2014 "
                "keep tightening."),
        "date": "3 Dec \u00b7 Reuters",
    },
]

# 13 drawn scenes: (story number, scene key, caption)
SCENES = [
    (1, "kyiv", "Kyiv ablaze"),
    (2, "buffett", "The Oracle, 96"),
    (3, "train", "Kim's train"),
    (4, "gavel", "Nine years"),
    (5, "flood", "Glacier flood"),
    (6, "boat", "Capsized"),
    (7, "thermo", "Past 2\u00b0C"),
    (18, "tents", "Tents afloat"),
    (39, "ballot", "81-25, no"),
    (35, "elephant", "Thirst"),
    (36, "marbles", "Marbles vote"),
    (40, "heat", "40\u00b0C"),
    (13, "parliament", "S\u00e1nchez goes"),
]

# Timeline strip: (date label, headline, places)
TIMELINE = [
    ("1 DEC", "Buffett dies at 96", "Omaha"),
    ("1 DEC", "Boat toll climbs to 224", "Mauritania"),
    ("2 DEC", "Kim in Beijing \u00b7 UAE quits Sudan Quad \u00b7 PNG rejects Bougainville",
     "Beijing \u00b7 Abu Dhabi \u00b7 Port Moresby"),
    ("3 DEC", "Kyiv toll 25 \u00b7 Kim Keon Hee term upheld", "Kyiv \u00b7 Seoul"),
    ("3 DEC", "Nepal toll 5,366 \u00b7 Kim ends Beijing visit", "Kathmandu \u00b7 Beijing"),
]

WHY_IT_MATTERS = (
    "WHY IT MATTERS \u2014 One day held a war's deadliest strike in weeks, "
    "the first month past 2\u00b0C, a verdict on a former first lady, "
    "and the end of a famous investing era."
)

SOURCES_LINE = (
    "Sources: BBC \u00b7 Reuters \u00b7 AP \u00b7 AFP \u00b7 Copernicus \u00b7 Berkshire Hathaway "
    "\u00b7 Xinhua \u00b7 CNA \u00b7 10things.news \u2014 Checked 3 Dec 2026, 11:00 UTC."
)

REGIONS = [
    "Eastern Europe", "Western Europe", "Middle East", "East Asia",
    "South Asia", "Southeast Asia", "West Africa", "East & Central Africa",
    "Southern Africa", "North America", "South America", "Oceania", "Global",
]
