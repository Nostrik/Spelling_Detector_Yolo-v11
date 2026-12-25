import streamlit as st
import hashlib
import hmac

from loguru import logger


def verify_password(password: str) -> bool:
    """
    1. Converts the entered password to bytes.
    2. Gets the saved salt from secrets.toml.
    3. Generates a PBKDF2 hash.
    4. Converts the hash to a hex string.
    5. Compares it with the saved hash.
    6. Returns True or False.
    :param password:
    :return: bool
    """
    logger.debug('Start verify password')
    verify_result = hashlib.pbkdf2_hmac(
        hash_name='sha256',
        password=password.encode("utf-8"),
        salt=bytes.fromhex(st.secrets["auth"]["salt"]),
        iterations=600_000,
    )
    verify_result = verify_result.hex()
    result_compare = hmac.compare_digest(verify_result, st.secrets["auth"]["password"])
    if result_compare:
        logger.info('Password is valid')
        return True
    logger.warning('Invalid password')
    return False


def user_login():
    """
    1. Shows the login form.
    2. Gets username and password.
    3. Checks the username using st.secrets.
    4. Checks the password with verify_password().
    5. If everything is correct, sets authenticated to True.
    6. If the data is wrong, shows an error message.
    :return:
    """
    st.space("large")

    with st.container(horizontal_alignment="center"):
        with st.form("login_form", width=350):
            st.subheader("Вход")
            username = st.text_input("Логин")
            password = st.text_input("Пароль", type="password")
            submitted = st.form_submit_button("Войти", width="stretch")
        if submitted:
            logger.info('User sent form')
            if username == st.secrets["auth"]["username"] and verify_password(password=password):
                logger.info('Authentication successful')
                st.session_state["authenticated"] = True
                st.rerun()
            else:
                logger.warning('Invalid username or password')
                return st.error("Invalid username or password")


def user_logout():
    """
    1. Sets authenticated to False.
    2. Logs the user out.
    3. Refreshes the app using st.rerun()
    :return:
    """
    logger.info('User logout')
    st.session_state["authenticated"] = False
    st.rerun()
