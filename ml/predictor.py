from services.gender_service import predict_gender
from services.nationality_service import get_nationality


def predict_name(name: str) -> dict:
    return {
        'gender': predict_gender(name),
        'nationality': get_nationality(name)
    }
