```
cd mlops-credit-risk
python3 -m venv venv
source venv/bin/activate
pip install --upgrade pip


pip install fastapi uvicorn pydantic pandas numpy scikit-learn joblib python-dotenv

python -c "import fastapi, pandas, sklearn; print('All good')"

pip freeze > requirements.txt

deactivate
```


python -c "import pandas as pd; print(pd.read_csv('data/processed/transactions_clean.csv').columns)"

uvicorn api.main:app --reload
http://127.0.0.1:8000/docs

d
docker pull python:3.9-slim
docker build -t fraud-ml-api:1.0 .
docker run -p 8000:8000 fraud-ml-api:1.0
http://localhost:8000/docs
