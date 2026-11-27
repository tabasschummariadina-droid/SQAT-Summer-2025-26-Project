import pytest

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import StaleElementReferenceException


# ============================================================
# WEBSITE AND VALID LOGIN DETAILS
# ============================================================

URL = "http://localhost:8081/Gym_Management_Frontend/View/login.php"

VALID_USERNAME = "Maria"
VALID_PASSWORD = "123456"


# ============================================================
# BROWSER FIXTURE
# ============================================================

@pytest.fixture
def driver():

    options = Options()

    # Disable Chrome password/autofill popups
    options.add_experimental_option(
        "prefs",
        {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False,
            "autofill.password_enabled": False,
            "profile.password_manager_leak_detection": False
        }
    )

    driver = webdriver.Chrome(options=options)

    driver.maximize_window()

    yield driver

    driver.quit()


# ============================================================
# COMMON LOGIN FUNCTION
# ============================================================

def login(driver, username, password):

    driver.get(URL)

    wait = WebDriverWait(driver, 10)

    # Username
    username_box = wait.until(
        EC.presence_of_element_located(
            (By.ID, "name")
        )
    )

    # Password
    password_box = wait.until(
        EC.presence_of_element_located(
            (By.ID, "password")
        )
    )

    username_box.send_keys(username)

    password_box.send_keys(password)

    # Login button
    login_button = wait.until(
        EC.element_to_be_clickable(
            (
                By.CSS_SELECTOR,
                "input[type='submit'][value='Login']"
            )
        )
    )

    login_button.click()


# ============================================================
# TC-01
# Verify login with valid username and password
# ============================================================

def test_valid_login(driver):

    login(driver, VALID_USERNAME, VALID_PASSWORD)

    wait = WebDriverWait(driver, 10)

    # Give the application time to process the login
    wait.until(
        lambda d: d.find_element(
            By.TAG_NAME,
            "body"
        )
    )

    # Print the result so we can see what Selenium receives
    print("\n========================================")
    print("TC-01: VALID LOGIN")
    print("========================================")
    print("Current URL:")
    print(driver.current_url)

    print("\nPage text after login:")
    print(driver.find_element(By.TAG_NAME, "body").text)

    print("========================================\n")

    # Check that login was successful.
    #
    # The application may keep the same URL after login,
    # so we check the page content instead of the URL.

    body_text = driver.find_element(
        By.TAG_NAME,
        "body"
    ).text

    assert "Dashboard" in body_text


# ============================================================
# TC-02
# Verify login with invalid / wrong password
# ============================================================

def test_wrong_password(driver):

    login(
        driver,
        VALID_USERNAME,
        "WrongPassword123"
    )

    wait = WebDriverWait(driver, 10)

    # Wait until the error message appears
    message = wait.until(
        lambda d: (
            d.find_element(
                By.TAG_NAME,
                "body"
            ).text
            if "Invalid Password"
            in d.find_element(
                By.TAG_NAME,
                "body"
            ).text
            else False
        )
    )

    assert "Invalid Password" in message


# ============================================================
# TC-03
# Verify login with short username
# ============================================================

def test_short_username(driver):

    driver.get(URL)

    wait = WebDriverWait(driver, 10)

    # Username
    username_box = wait.until(
        EC.presence_of_element_located(
            (By.ID, "name")
        )
    )

    # Password
    password_box = wait.until(
        EC.presence_of_element_located(
            (By.ID, "password")
        )
    )

    username_box.send_keys("abc")

    password_box.send_keys("12345")

    # Login button
    login_button = wait.until(
        EC.element_to_be_clickable(
            (
                By.CSS_SELECTOR,
                "input[type='submit'][value='Login']"
            )
        )
    )

    login_button.click()

    # Wait for alert
    alert = wait.until(
        EC.alert_is_present()
    )

    assert "Name/Username must be at least 5 characters" in alert.text

    alert.accept()


# ============================================================
# TC-04
# Verify login with short password
# ============================================================

def test_short_password(driver):

    driver.get(URL)

    wait = WebDriverWait(driver, 10)

    # Username
    username_box = wait.until(
        EC.presence_of_element_located(
            (By.ID, "name")
        )
    )

    # Password
    password_box = wait.until(
        EC.presence_of_element_located(
            (By.ID, "password")
        )
    )

    username_box.send_keys("validusername")

    password_box.send_keys("123")

    # Login button
    login_button = wait.until(
        EC.element_to_be_clickable(
            (
                By.CSS_SELECTOR,
                "input[type='submit'][value='Login']"
            )
        )
    )

    login_button.click()

    # Wait for alert
    alert = wait.until(
        EC.alert_is_present()
    )

    assert "Password must be at least 5 characters" in alert.text

    alert.accept()


# ============================================================
# TC-05
# Verify registration without agreeing to
# Terms and Conditions
# ============================================================

def test_registration_without_agreeing_terms(driver):

    registration_url = (
        "http://localhost:8081/"
        "Gym_Management_Frontend/View/registration.php"
    )

    driver.get(registration_url)

    wait = WebDriverWait(driver, 10)

    # Name
    wait.until(
        EC.presence_of_element_located(
            (By.ID, "name")
        )
    ).send_keys("Test User")

    # Email
    wait.until(
        EC.presence_of_element_located(
            (By.ID, "email")
        )
    ).send_keys("testuser@example.com")

    # Gender
    wait.until(
        EC.presence_of_element_located(
            (By.ID, "male")
        )
    ).click()

    # Phone
    wait.until(
        EC.presence_of_element_located(
            (By.ID, "phone")
        )
    ).send_keys("01700000000")

    # Date of Birth
    wait.until(
        EC.presence_of_element_located(
            (By.ID, "dob")
        )
    ).send_keys("01/01/2000")

    # Membership
    wait.until(
        EC.presence_of_element_located(
            (By.ID, "membership")
        )
    ).send_keys("Basic")

    # Address
    wait.until(
        EC.presence_of_element_located(
            (By.ID, "address")
        )
    ).send_keys("Test Address")

    # Username
    wait.until(
        EC.presence_of_element_located(
            (By.ID, "username")
        )
    ).send_keys("testuser123")

    # Password
    wait.until(
        EC.presence_of_element_located(
            (By.ID, "password")
        )
    ).send_keys("testpass123")

    # Confirm Password
    wait.until(
        EC.presence_of_element_located(
            (By.ID, "confirmPassword")
        )
    ).send_keys("testpass123")

    # IMPORTANT:
    # We DO NOT click the Terms and Conditions checkbox.

    # Register button
    register_button = wait.until(
        EC.element_to_be_clickable(
            (
                By.CSS_SELECTOR,
                "input[type='submit'][value='Register']"
            )
        )
    )

    register_button.click()

    # Wait for the message.
    #
    # The page may reload after clicking Register,
    # so we catch StaleElementReferenceException.

    def terms_message_present(driver):

        try:

            body_text = driver.find_element(
                By.TAG_NAME,
                "body"
            ).text

            if "Please agree to the Terms and Conditions" in body_text:
                return body_text

            return False

        except StaleElementReferenceException:

            return False

    message = wait.until(
        terms_message_present
    )

    assert "Please agree to the Terms and Conditions" in message


# ============================================================
# TC-06
# Verify registration with mismatched passwords
# ============================================================

def test_registration_password_mismatch(driver):

    registration_url = (
        "http://localhost:8081/"
        "Gym_Management_Frontend/View/registration.php"
    )

    driver.get(registration_url)

    wait = WebDriverWait(driver, 10)

    # Name
    wait.until(
        EC.presence_of_element_located(
            (By.ID, "name")
        )
    ).send_keys("Test User")

    # Email
    wait.until(
        EC.presence_of_element_located(
            (By.ID, "email")
        )
    ).send_keys("testuser2@example.com")

    # Gender
    wait.until(
        EC.presence_of_element_located(
            (By.ID, "male")
        )
    ).click()

    # Phone
    wait.until(
        EC.presence_of_element_located(
            (By.ID, "phone")
        )
    ).send_keys("01700000001")

    # Date of Birth
    wait.until(
        EC.presence_of_element_located(
            (By.ID, "dob")
        )
    ).send_keys("01/01/2000")

    # Membership
    wait.until(
        EC.presence_of_element_located(
            (By.ID, "membership")
        )
    ).send_keys("Basic")

    # Address
    wait.until(
        EC.presence_of_element_located(
            (By.ID, "address")
        )
    ).send_keys("Test Address")

    # Username
    wait.until(
        EC.presence_of_element_located(
            (By.ID, "username")
        )
    ).send_keys("testuser456")

    # Password
    wait.until(
        EC.presence_of_element_located(
            (By.ID, "password")
        )
    ).send_keys("testpass123")

    # Different Confirm Password
    wait.until(
        EC.presence_of_element_located(
            (By.ID, "confirmPassword")
        )
    ).send_keys("differentpass123")

    # Agree to Terms and Conditions
    wait.until(
        EC.presence_of_element_located(
            (By.ID, "condition")
        )
    ).click()

    # Register button
    register_button = wait.until(
        EC.element_to_be_clickable(
            (
                By.CSS_SELECTOR,
                "input[type='submit'][value='Register']"
            )
        )
    )

    register_button.click()

    # Wait for alert
    alert = wait.until(
        EC.alert_is_present()
    )

    assert "Passwords do not match" in alert.text

    alert.accept()
