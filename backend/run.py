from app import create_app
from configurar_admin import load_local_settings

app = create_app(load_local_settings())

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5002)
