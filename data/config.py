NOTIFIER_FREQUENCY = 60 * 15 # seconds

SQL_PATH = './data/proposals.db'

TG_BOT_API_TOKEN = 'insert_your_bot_api_token'
CHAT_ID = 1   # insert chat id, even if tarts with -
MESSAGE_THREAD_ID = 1 # insert MESSAGE_THREAD id

NOTIFIER_REMINDER_MODES = {
        "SOFT": (range(345_600, 3_036_800), 86_400),
        "MEDIUM": (range(172_800, 345_600), 43_200),
        "HARD": (range(86_400, 172_800), 21_600),
        "EXTREME": (range(0, 86_400), 1800)
}

NETWORKS = [
    # Example 1: Single LCD API endpoint (simple format)
    # NOTE: Replace validator addresses with your own Citizen Web3 validator addresses
    {
        "name": "qwoyn",
        "lcd_api": "https://api-qwoyn.cosmos-spaces.cloud",
        "validator": "YOUR_QWOYN_VALIDATOR_ADDRESS",
        "prefix": "qwoyn",
        "explorer": "https://cyb.ai/senate/"
    },
    # Example 2: Multiple LCD API endpoints with automatic fallback (recommended)
    {
        "name": "bostrom",
        "lcd_endpoints": [  # Use lcd_endpoints (array) instead of lcd_api (string)
            "http://jupiter.cybernode.ai:36317",
            "https://lcd.bostrom.cybernode.ai",
            "https://api.bostrom.citizenweb3.com"  # Will fallback if first fails
        ],
        "validator": "YOUR_BOSTROM_VALIDATOR_ADDRESS",
        "prefix": "bostrom",
        "explorer": "https://cyb.ai/senate/"
    },
    {
        "name": "osmosis",
        "lcd_endpoints": [
            "https://lcd.osmosis.zone",
            "https://api-osmosis.cosmos-spaces.cloud",
            "https://rest.osmosis.interbloc.org"
        ],
        "validator": "YOUR_OSMOSIS_VALIDATOR_ADDRESS",
        "prefix": "osmo",
        "explorer": "https://www.mintscan.io/osmosis/proposals/"
    },
    {
        "name": "juno",
        "lcd_endpoints": [
            "https://lcd-juno.itastakers.com",
            "https://api-juno.cosmos-spaces.cloud",
            "https://rest.juno.silknodes.io"
        ],
        "validator": "YOUR_JUNO_VALIDATOR_ADDRESS",
        "prefix": "juno",
        "explorer": "https://www.mintscan.io/juno/proposals/"
    },
    {
        "name": "stargaze",
        "lcd_endpoints": [
            "https://rest.stargaze-apis.com",
            "https://api-stargaze.cosmos-spaces.cloud",
            "https://stargaze-api.polkachu.com"
        ],
        "validator": "YOUR_STARGAZE_VALIDATOR_ADDRESS",
        "prefix": "stars",
        "explorer": "https://www.mintscan.io/stargaze/proposals/"
    },
    {
        "name": "gravity",
        "lcd_endpoints": [
            "https://api-gravitybridge.cosmos-spaces.cloud",
            "https://gravitychain.io:1317",
            "https://gravity-api.polkachu.com"
        ],
        "validator": "YOUR_GRAVITY_VALIDATOR_ADDRESS",
        "prefix": "gravity",
        "explorer": "https://www.mintscan.io/gravity-bridge/proposals/"
    },
    {
        "name": "evmos",
       "lcd_endpoints": [
           "https://rest.evmos.lava.build",
           "https://evmos-api.polkachu.com",
           "https://api-evmos.cosmos-spaces.cloud"
       ],
       "validator": "YOUR_EVMOS_VALIDATOR_ADDRESS",
       "prefix": "evmos",
       "explorer": "https://www.mintscan.io/evmos/proposals/"
    },
    {
        "name": "crescent",
        "lcd_endpoints": [
            "https://mainnet.crescent.network:1317",
            "https://api-crescent.cosmos-spaces.cloud",
            "https://crescent-api.polkachu.com"
        ],
        "validator": "YOUR_CRESCENT_VALIDATOR_ADDRESS",
        "prefix": "cre",
        "explorer": "https://www.mintscan.io/crescent/proposals/"
    },
    {
        "name": "omniflix",
        "lcd_endpoints": [
            "https://rest.omniflix.nodestake.top",
            "https://api-omniflixhub.cosmos-spaces.cloud",
            "https://omniflix-api.polkachu.com"
        ],
        "validator": "YOUR_OMNIFLIX_VALIDATOR_ADDRESS",
        "prefix": "omniflix",
        "explorer": "https://www.mintscan.io/omniflix/proposals/"
    },
    {
        "name": "cosmoshub",
        "lcd_endpoints": [
            "https://lcd.cosmos.network",
            "https://api-cosmoshub.cosmos-spaces.cloud",
            "https://rest.cosmos.directory/cosmoshub"
        ],
        "validator": "YOUR_COSMOSHUB_VALIDATOR_ADDRESS",
        "prefix": "cosmos",
        "explorer": "https://www.mintscan.io/cosmos/proposals/"
    },
    {
        "name": "desmos",
        "lcd_endpoints": [
            "https://api.mainnet.desmos.network",
            "https://api-desmos.cosmos-spaces.cloud",
            "https://desmos-api.polkachu.com"
        ],
        "validator": "YOUR_DESMOS_VALIDATOR_ADDRESS",
        "prefix": "desmos",
        "explorer": "https://www.mintscan.io/desmos/proposals/"
    },
    {
        "name": "stride",
        "lcd_endpoints": [
            "https://stride-api.polkachu.com",
            "https://api-stride.cosmos-spaces.cloud",
            "https://stride.api.m.stavr.tech"
        ],
        "validator": "YOUR_STRIDE_VALIDATOR_ADDRESS",
        "prefix": "stride",
        "explorer": "https://www.mintscan.io/stride/proposals/"
    },
    {
        "name": "composable-finance",
        "lcd_endpoints": [
            "https://api-composable.cosmos-spaces.cloud",
            "https://composable-api.polkachu.com",
            "https://centauri-rest.validavia.me"
        ],
        "validator": "YOUR_COMPOSABLE_VALIDATOR_ADDRESS",
        "prefix": "centauri",
        "explorer": "https://ping.pub/Centauri/gov"
    },
   # Uncomment and configure to add Namada support
   # {
   #     "name": "namada",
   #     "provider": "namada",  # Required for Namada
   #     "validator_address": "tnam1qqwemkdvpvnqs3djdz23lhu0aeuun59vxje7pqp3",  # Your Namada validator address
   #     "indexers": [
   #         "https://indexer.namada.citizenweb3.com",  # Citizen Web3
   #         "https://indexer.namada.net",  # Heliax (official)
   #         "https://index-namada.5elementsnodes.com",  # 5ElementsNodes
   #         "https://namada-indexer.denodes.xyz",  # deNodes
   #         "https://namada-indexer.wavefive.xyz"  # Wavefive
   #     ],
   #     "explorer": "https://validatorinfo.com/networks/namada/proposal/"
   # },
   # Uncomment to add AtomOne support (uses gov v1 API)
   # {
   #     "name": "atomone",
   #     "gov_version": "v1",  # Required: AtomOne uses modern gov v1 API
   #     "lcd_api": "https://api.atomone.citizenweb3.com",
   #     "validator": "atonevaloper1...",  # Your AtomOne validator address
   #     "prefix": "atone",
   #     "explorer": "https://validatorinfo.com/networks/atomone/proposal/"
   # },
]

PHRASES = {
        "SOFT": [
            'Hey 😀 Looks like its new proposal in the Cosmos ecosystem',
            'Take your time. But remember, you have to vote anyway! 😴',
            'Hello! Have a look to a new proposal! 😀',
            'Probably is there something interesting here? 🧐',
            'Yet another drama or not? 🤡',

        ],
        "MEDIUM": [
            'Tik-tok! The time has come! Your decision ❓',
            'I understand youre guys very busy 🥸🥸🥸, but one of the responsibilities of a validator is voting ‼️',
            'Just take a look on that, maybe is something interesting here...'
            'You havent voted yet? 😱😱😱'
        ],
        "HARD": [
            'Vote abstain if you have no idea 💩',
            'Yes? No? Abstain? No with veto? Hurry up, lets decide! 👊👊👊',
            'You have to vote. Please. 🤐',
            'There is no time for thinking! Decision! 👿'
        ],
        "EXTREME": [
            'You wanna die or what?',
            'I know a lot of irresponsible validators but you... 💩💩💩',
            'Wanna lose all of your delegators? You are close to.',
            'D E C I S I O N',
            'Hey 🤬. Get your butt up and vote!'
        ]
}
