Pre entrega: Automation
Alumno: Mallqui Joe

Este proyecto implemente los test de automatizacion con selenium y pytest en la pagina Saucedemo, como parte de la pre entrega.

El objetivo es automatizar las siguientes flujos.
Login con las credenciales correspondientes y que las validen
Navegacion por el inventario y verificar el producto
Agregar un producto al carrito.

Tecnologias usadas.

Python 3.13
Selenium
Pytest
Pytest-HTML
Webdriver-Manager.

La estructura del proyecto.
La carpeta principal con 3 supcarpetas(reports/ tests/ Utils/).
-----
Despues de clonar el repositorio se tiene que preparar el entorno virtuañ.
Se instala lo siguiente.
//python -m venv venv//.

//venv\Scripts\activate   # Si estas usando Windows
y despues instalas las dependencias


pip install -r requirements.txt

-----
Para ejecutar el test usas
pytest -v

y para generar el reporte ne html
pytest -v --html=reports/reporte.html
