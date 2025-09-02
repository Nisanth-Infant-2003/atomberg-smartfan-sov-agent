def calculate_sov(total_mentions, atomberg_mentions, competitor_mentions):
    atomberg_share = atomberg_mentions / total_mentions if total_mentions else 0
    competitor_share = competitor_mentions / total_mentions if total_mentions else 0
    return atomberg_share, competitor_share
