from utils.selenium_utils import login, find_first_product, go_to_cart, get_cart_items
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_login_success(driver):
    """Automatización del login y validación del inventario."""
    login(driver)
    wait = WebDriverWait(driver, 10)

    # Verifica que la URL sea  /inventory.html
    assert "/inventory.html" in driver.current_url, f"URL incorrecta: {driver.current_url}"

    # Verifica que aparezca el título de la página
    title_el = wait.until(EC.presence_of_element_located((By.CLASS_NAME, "title")))
    assert "product" in title_el.text.lower()

def test_inventory_navigation(driver):
    """Verifica el título del inventario y la presencia de productos."""
    login(driver)
    wait = WebDriverWait(driver, 10)

    title_el = wait.until(EC.presence_of_element_located((By.CLASS_NAME, "title")))
    assert "product" in title_el.text.lower()

    first = find_first_product(driver)
    assert first["name"]
    assert first["price"]

    print(f"Primer producto: {first['name']} - {first['price']}")

    menu = driver.find_element(By.ID, "react-burger-menu-btn")
    assert menu.is_displayed()

def test_add_product_to_cart(driver):
    """Agrega un producto al carrito y valida que aparezca correctamente."""
    login(driver)
    wait = WebDriverWait(driver, 10)

    first = find_first_product(driver)
    first["add_button"].click()

    badge = wait.until(EC.presence_of_element_located((By.CLASS_NAME, "shopping_cart_badge")))
    assert badge.text == "1"

    go_to_cart(driver)
    cart_items = get_cart_items(driver)
    assert any(first["name"] == it["name"] for it in cart_items)
