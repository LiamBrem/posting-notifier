"""Company watchlist and alternate names used in job listings."""
import re


# Canonical company name -> alternate labels that identify the same employer.
WATCHLIST = {
    "Anthropic": ("Antrhopic",),
    "OpenAI": (),
    "Google": (),
    "Etched": ("Etched AI",),
    "Flapping Airplanes": (),
    "Modal": ("Modal Labs", "Modal.com"),
    "Cognition": ("Cognition AI", "Cognition Labs", "Cognition AI Labs"),
    "Hyperliquid": ("Hyperliquid Labs",),
    "SIG": ("Susquehanna", "Susquehanna International Group",
            "Susquehanna International Group (SIG)"),
    "SpaceX": ("Space Exploration Technologies",),
    "Polymarket": (),
    "General Intuition": (),
    "Applied Intuition": (),
    "Databricks": (),
    "Ramp": ("Ramp Business",),
    "Snowflake": ("Snowflake Computing",),
    "Vercel": (),
    "Waymo": (),
    "Mercor": (),
    "Baseten": (),
    "Whop": (),
    "Recursive": ("Recursive Superintelligence",),
    "Stripe": (),
    "Long Lake": ("Long Lake Management",),
    "Harmonic": ("Harmonic AI",),
    "Nvidia": (),
    "Apple": (),
    "Netflix": (),
    "Prime Intellect": (),
    "Periodic Labs": (),
    "Fireworks AI": ("Fireworks",),
    "PlanetScale": (),
    "Millennium": ("Millennium Management",),
    "AMI Labs": (),
    "Together AI": (),
    "Harvey": ("Harvey AI",),
    "Browserbase": (),
    "Decagon": ("Decagon AI",),
    "Airbnb": (),
    "Uber": ("Uber Technologies",),
    "Notion": ("Notion Labs",),
    "Factory": ("Factory AI",),
    "Linear": ("Linear.app", "Linear Orbit"),
    "LinkedIn": (),
    "Perplexity": ("Perplexity AI",),
    "Nuro": (),
    "DoorDash": (),
    "Replit": (),
    "Plaid": (),
    "Lovable": (),
    "Supabase": (),
    "Cloudflare": (),
    "Greptile": (),
    "CodeRabbit": ("CodeRabbit AI",),
}
LEGAL_SUFFIXES = {"co", "company", "corp", "corporation", "inc", "incorporated",
                  "limited", "llc", "llp", "lp", "ltd", "pbc", "plc"}


def tokens(text):
    return re.findall(r"[a-z0-9]+", text.lower())


def _normalize(name):
    words = tokens(name)
    while len(words) > 1 and words[-1] in LEGAL_SUFFIXES:
        words.pop()
    return "".join(words)


_COMPANY_KEYS = {
    _normalize(label): _normalize(company)
    for company, aliases in WATCHLIST.items()
    for label in (company, *aliases)
}


def watched_company_key(name):
    """Return a canonical key for a watchlisted label, or None."""
    return _COMPANY_KEYS.get(_normalize(name))
