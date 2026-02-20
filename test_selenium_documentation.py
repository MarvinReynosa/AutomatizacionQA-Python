# test_selenium_documentation.py
import pytest
import logging
import os
import time
import random
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, ElementClickInterceptedException
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options

from video_recorder import ScreenRecorder

# Configurar logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class TestSeleniumDocumentation:
    """Prueba de navegacion a documentacion de Selenium"""
    
    # Constantes
    SCREENSHOT_DIR = "screenshots"
    BASE_URL = "https://www.google.com"
    SEARCH_TERM = "Documentacion de selenium"
    
    def setup_method(self):
        """Configuracion antes de cada prueba (equivalente a @BeforeClass)"""
        logger.info("=== INICIANDO SESION DE SELENIUM ===")
        
        # Iniciar grabación de video
        self.recorder = ScreenRecorder()
        self.recorder.start_recording()
        
        # Configurar opciones de Chrome (anti-detección)
        chrome_options = Options()
        chrome_options.add_argument("--start-maximized")
        chrome_options.add_argument("--disable-notifications")
        chrome_options.add_argument("--remote-allow-origins=*")
        chrome_options.add_argument("--disable-blink-features=AutomationControlled")
        chrome_options.add_argument("--disable-web-security")
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--disable-features=VizDisplayCompositor")
        chrome_options.add_argument("--disable-gpu")
        chrome_options.add_argument("--disable-infobars")
        
        # Excluir switches de automatización
        chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
        chrome_options.add_experimental_option("useAutomationExtension", False)
        
        # User agent real
        chrome_options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36")
        
        # Preferencias
        prefs = {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False
        }
        chrome_options.add_experimental_option("prefs", prefs)
        
        # Inicializar driver con WebDriver Manager
        service = Service(ChromeDriverManager().install())
        self.driver = webdriver.Chrome(service=service, options=chrome_options)
        
        # Ocultar automatización con JavaScript
        self.driver.execute_script(
            "Object.defineProperty(navigator, 'webdriver', {get: () => undefined});"
        )
        
        # Configurar espera explícita
        self.wait = WebDriverWait(self.driver, 10)
        
        # Crear directorio para screenshots
        self._create_screenshot_directory()
        
        logger.info(f"Navegador: Chrome (modo anti-deteccion)")
        logger.info(f"URL Base: {self.BASE_URL}")
    
    def teardown_method(self):
        """Limpieza despues de cada prueba (equivalente a @AfterClass)"""
        logger.info("\n=== FINALIZANDO SESION DE SELENIUM ===")
        
        if self.driver:
            self.driver.quit()
        
        self.recorder.stop_recording()
        logger.info(f"Screenshots guardados en: {os.path.abspath(self.SCREENSHOT_DIR)}")
    
    def test_google_search(self):
        """Paso 1 y 2: Navegar a Google y buscar"""
        logger.info("\n--- Paso 1: Navegar a Google ---")
        self.driver.get(self.BASE_URL)
        self._wait_for_page_load()
        self._take_screenshot("01_google_home")
        
        logger.info(f"--- Paso 2: Buscar '{self.SEARCH_TERM}' ---")
        search_box = self.wait.until(
            EC.presence_of_element_located((By.NAME, "q"))
        )
        self._type_like_human(search_box, self.SEARCH_TERM)
        search_box.send_keys(u'\ue007')  # Keys.ENTER
        self._wait_for_page_load()
        self._take_screenshot("02_google_results")
        
        # Verificar CAPTCHA
        self._check_for_captcha()
        
        # Paso 3: Hacer clic en enlace de documentación
        logger.info("--- Paso 3: Hacer clic en enlace de documentacion ---")
        self._click_selenium_documentation_link()
        self._wait_for_page_load()
        self._take_screenshot("03_selenium_documentation")
    
    def test_navigate_side_menu(self):
        """Paso 4: Navegar por los items del menu lateral"""
        logger.info("\n--- Paso 4: Navegar por los items del menu lateral ---")
        
        # Verificar URL correcta
        current_url = self.driver.current_url
        if "selenium.dev/documentation" not in current_url:
            logger.info("No estamos en la pagina de documentacion. Navegando directamente...")
            self.driver.get("https://www.selenium.dev/documentation/")
            self._wait_for_page_load()
        
        self._take_screenshot("04_documentation_start")
        
        # Items del menu
        menu_items = [
            "Overview",
            "WebDriver",
            "Selenium Manager",
            "Grid",
            "IE Driver Server",
            "IDE",
            "Test Practices",
            "Legacy"
        ]
        
        for item in menu_items:
            try:
                logger.info(f"Navegando a: {item}")
                
                # Buscar elemento del menu
                menu_element = self._find_menu_item(item)
                
                if menu_element and menu_element.is_displayed():
                    # Scroll suave hacia el elemento
                    self.driver.execute_script(
                        "arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});",
                        menu_element
                    )
                    
                    try:
                        menu_element.click()
                    except ElementClickInterceptedException:
                        self.driver.execute_script("arguments[0].click();", menu_element)
                    
                    self._wait_for_page_load()
                    self._take_screenshot(f"success_{item.replace(' ', '_')}")
                    logger.info(f"Navegacion exitosa a: {item}")
                else:
                    logger.warning(f"No se encontro el elemento del menu: {item}")
                    self._take_screenshot(f"error_{item.replace(' ', '_')}")
                    
            except Exception as e:
                logger.error(f"Error al navegar a: {item} - {str(e)}")
                self._take_screenshot(f"error_{item.replace(' ', '_')}")
        
        self._take_screenshot("05_navigation_complete")
        logger.info("=== Navegacion por el menu completada ===")
    
    # ========== METODOS AUXILIARES ==========
    
    def _type_like_human(self, element, text):
        """Escribe texto como humano (con pausas entre letras)"""
        for char in text:
            element.send_keys(char)
            time.sleep(random.uniform(0.05, 0.15))
    
    def _wait_for_page_load(self, timeout=10):
        """Espera a que la pagina cargue completamente"""
        try:
            wait = WebDriverWait(self.driver, timeout)
            wait.until(lambda driver: driver.execute_script("return document.readyState") == "complete")
        except TimeoutException:
            logger.warning("La pagina tardo demasiado en cargar.")
    
    def _take_screenshot(self, filename):
        """Toma una captura de pantalla"""
        if self.driver:
            try:
                # Crear directorio si no existe
                os.makedirs(self.SCREENSHOT_DIR, exist_ok=True)
                
                # Generar nombre unico si el archivo ya existe
                filepath = os.path.join(self.SCREENSHOT_DIR, f"{filename}.png")
                counter = 1
                while os.path.exists(filepath):
                    filepath = os.path.join(self.SCREENSHOT_DIR, f"{filename}_{counter}.png")
                    counter += 1
                
                # Guardar screenshot
                self.driver.save_screenshot(filepath)
                logger.info(f"Captura guardada: {os.path.basename(filepath)}")
            except Exception as e:
                logger.error(f"No se pudo tomar la captura: {filename} - {str(e)}")
    
    def _create_screenshot_directory(self):
        """Crea el directorio para screenshots"""
        os.makedirs(self.SCREENSHOT_DIR, exist_ok=True)
        logger.info(f"Directorio creado: {os.path.abspath(self.SCREENSHOT_DIR)}")
    
    def _check_for_captcha(self):
        """Verifica si hay CAPTCHA y pausa para resolucion manual"""
        page_source = self.driver.page_source.lower()
        if any(word in page_source for word in ["captcha", "robot", "automated"]):
            logger.warning("ATENCION! Posible captcha detectado")
            self._take_screenshot("posible_captcha")
            logger.info("Esperando 5 segundos para resolucion manual...")
            time.sleep(5)
    
    def _click_selenium_documentation_link(self):
        """Hace clic en el enlace correcto de documentacion de Selenium"""
        try:
            # opcion 1: Buscar por texto en h3
            links = self.driver.find_elements(By.XPATH, "//a/h3|//a//h3")
            clicked = False
            
            for link in links:
                link_text = link.text.lower()
                if ("selenium" in link_text and 
                    any(word in link_text for word in ["documentation", "documentacion", "docs"])):
                    link.click()
                    clicked = True
                    logger.info(f"Enlace encontrado por texto: {link.text}")
                    break
            
            # opcon 2: Buscar por URL
            if not clicked:
                selenium_link = self.wait.until(
                    EC.element_to_be_clickable((By.XPATH, "//a[contains(@href, 'selenium.dev')]"))
                )
                selenium_link.click()
                logger.info("Enlace encontrado por URL")
                
        except Exception as e:
            logger.error(f"Error al hacer clic en el enlace: {str(e)}")
            self._take_screenshot("error_clicking_link")
    
    def _find_menu_item(self, item_name):
        """Busca un elemento del menu usando multiples selectores"""
        selectors = [
            f"//a[contains(text(), '{item_name}')]",
            f"//span[contains(text(), '{item_name}')]/..",
            f"//div[contains(text(), '{item_name}')]/..",
            f"//*[contains(@class, 'menu')]//*[contains(text(), '{item_name}')]",
            f"//nav//*[contains(text(), '{item_name}')]",
            f"//aside//*[contains(text(), '{item_name}')]",
            f"//a[@class='td-sidebar-link td-sidebar-link__page ' and contains(text(), '{item_name}')]"
        ]
        
        for selector in selectors:
            try:
                element = self.driver.find_element(By.XPATH, selector)
                if element.is_displayed():
                    return element
            except:
                continue
        return None

# Para ejecutar directamente
if __name__ == "__main__":
    pytest.main(["-v", "test_selenium_documentation.py"])