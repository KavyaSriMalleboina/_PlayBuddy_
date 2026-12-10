from sklearn.metrics.pairwise import cosine_similarity


WEIGHTS = {
    "sports": 0.40,
    "location": 0.25,
    "skill": 0.25,
    "age": 0.10
}


SKILL_LEVELS = {
    "beginner": 1,
    "intermediate": 2,
    "advanced": 3
}


def cosine_score(features1, features2):

    vocabulary = list(set(features1) | set(features2))

    vector1 = [
        int(feature in features1)
        for feature in vocabulary
    ]

    vector2 = [
        int(feature in features2)
        for feature in vocabulary
    ]

    return cosine_similarity(
        [vector1],
        [vector2]
    )[0][0]


def sports_similarity(user1, user2):

    sports1 = {
        item.sport_id
        for item in user1.sports
    }

    sports2 = {
        item.sport_id
        for item in user2.sports
    }

    return cosine_score(sports1, sports2)


def location_similarity(user1, user2):

    location1 = {
        f"country:{user1.country.strip().lower()}",
        f"state:{user1.state.strip().lower()}",
        f"city:{user1.city.strip().lower()}",
        f"area:{user1.area.strip().lower()}"
    }

    location2 = {
        f"country:{user2.country.strip().lower()}",
        f"state:{user2.state.strip().lower()}",
        f"city:{user2.city.strip().lower()}",
        f"area:{user2.area.strip().lower()}"
    }

    return cosine_score(location1, location2)


def age_similarity(user1, user2):

    age_difference = abs(user1.age - user2.age)

    return max(0, 1 - age_difference / 30)


def skill_compatibility(user1, user2):

    skills1 = {
        item.sport_id: item.playing_level.lower()
        for item in user1.sports
    }

    skills2 = {
        item.sport_id: item.playing_level.lower()
        for item in user2.sports
    }

    common_sports = set(skills1) & set(skills2)

    if not common_sports:
        return 0

    scores = []

    for sport_id in common_sports:

        level1 = SKILL_LEVELS.get(skills1[sport_id])
        level2 = SKILL_LEVELS.get(skills2[sport_id])

        if level1 is None or level2 is None:
            continue

        difference = abs(level1 - level2)

        scores.append(
            1 - difference / 2
        )

    if not scores:
        return 0

    return sum(scores) / len(scores)


def calculate_similarity(user1, user2):

    scores = {
        "sports": sports_similarity(user1, user2),
        "location": location_similarity(user1, user2),
        "skill": skill_compatibility(user1, user2),
        "age": age_similarity(user1, user2)
    }

    final_score = sum(
        scores[feature] * WEIGHTS[feature]
        for feature in WEIGHTS
    )

    return {
        "score": round(final_score * 100, 2),
        "breakdown": {
            feature: round(value * 100, 2)
            for feature, value in scores.items()
        }
    }