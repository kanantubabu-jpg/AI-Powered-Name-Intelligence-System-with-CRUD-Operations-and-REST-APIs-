import pickle
from pathlib import Path

from sklearn.feature_extraction.text import CountVectorizer
from sklearn.linear_model import LogisticRegression

from config import Config

MODEL_PATH = Path(Config.GENDER_MODEL_PATH)
VECTORIZER_PATH = Path(Config.GENDER_VECTORIZER_PATH)

_model = None
_vectorizer = None

GENDER_NAMES = [
    'alex', 'john', 'michael', 'david', 'robert', 'james', 'daniel', 'kevin', 'thomas', 'luke',
    'emma', 'olivia', 'ava', 'isabella', 'sophia', 'mia', 'amelia', 'charlotte', 'harper', 'evelyn'
]

GENDERS = [
    'male', 'male', 'male', 'male', 'male', 'male', 'male', 'male', 'male', 'male',
    'female', 'female', 'female', 'female', 'female', 'female', 'female', 'female', 'female', 'female'
]


def train_gender_model():
    vectorizer = CountVectorizer(analyzer='char_wb', ngram_range=(2, 4))
    x_train = vectorizer.fit_transform(GENDER_NAMES)

    model = LogisticRegression(max_iter=500)
    model.fit(x_train, GENDERS)

    MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)
    with MODEL_PATH.open('wb') as model_file:
        pickle.dump(model, model_file)

    with VECTORIZER_PATH.open('wb') as vectorizer_file:
        pickle.dump(vectorizer, vectorizer_file)

    return model, vectorizer


def load_gender_model():
    global _model, _vectorizer

    if _model is not None and _vectorizer is not None:
        return _model, _vectorizer

    if not MODEL_PATH.exists() or not VECTORIZER_PATH.exists():
        _model, _vectorizer = train_gender_model()
        return _model, _vectorizer

    with MODEL_PATH.open('rb') as model_file:
        _model = pickle.load(model_file)

    with VECTORIZER_PATH.open('rb') as vectorizer_file:
        _vectorizer = pickle.load(vectorizer_file)

    return _model, _vectorizer


def ensure_gender_model():
    load_gender_model()


def predict_gender(name: str) -> str:
    model, vectorizer = load_gender_model()
    if not name:
        return 'Unknown'

    prediction = model.predict(vectorizer.transform([name.lower()]))[0]
    return prediction.title()
