python -m venv venv --> crear entorno virtual

source venv/bin/activate --> en linux

venv\Scripts\Activate --> en windows

uvicorn app.main:app --reload --> correr el entorno de pruebas de manera local

pip freeze > requirements.txt --> generar el reqs.txt de nuevo (en caso de instalar nuevas dependencias)

pip install -r requirements.txt --> instalar todas las dependencias que haya en el archivo
