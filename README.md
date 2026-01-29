Backend:
pip install -r requirements.txt
python backend/model/train.py
uvicorn backend.main:app --reload

Frontend:
npm install
npm run dev
