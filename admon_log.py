#!/usr/bin/env python3
import streamlit as st
import sqlite3
import hashlib
from datetime import datetime
from streamlit_authenticator import Hasher


def make_hashes(password):
    return Hasher.hash_passwords(password)


def check_hashes(password, hashed_text):
    if make_hashes(password) == hashed_text:
        return hashed_text
    return False


def create_table():
    conn = sqlite3.connect(
        '/app/mini_aion/userdata.db',  # Aca está el archivo de la base de datos. En google '/app/mini_aion/userdata.db'
        # En local 'mini_aion/userdata.db'
        check_same_thread=False)
    c = conn.cursor()
    c.execute(
        'CREATE TABLE IF NOT EXISTS userstable(username TEXT,password TEXT,created TEXT, updated TEXT, PRIMARY KEY(username), UNIQUE(username))'
    )
    conn.commit()
    conn.close()


def add_data(username, password):
    conn = sqlite3.connect('mini_aion/userdata.db', check_same_thread=False)
    c = conn.cursor()
    creado = datetime.utcnow().isoformat()
    actualizado = creado
    c.execute(
        'INSERT INTO userstable(username,password,created,updated) VALUES (?,?,?,?)',
        (username, password, creado, actualizado))
    conn.commit()
    conn.close()


def login_user(username, password):
    conn = sqlite3.connect('mini_aion/userdata.db', check_same_thread=False)
    c = conn.cursor()
    c.execute('SELECT * FROM userstable WHERE username =? AND password = ?',
              (username, password))
    data = c.fetchall()
    conn.close()
    return data


def update_password(username, new_password):
    actualizado = datetime.utcnow().isoformat()
    conn = sqlite3.connect('mini_aion/userdata.db', check_same_thread=False)
    c = conn.cursor()
    c.execute(
        'UPDATE userstable SET password = ?, updated = ? WHERE username = ?',
        (new_password, actualizado, username))
    conn.commit()
    conn.close()


def view_all_users():
    conn = sqlite3.connect('mini_aion/userdata.db', check_same_thread=False)
    c = conn.cursor()
    c.execute('SELECT * FROM userstable')
    data = c.fetchall()
    conn.close()
    return data


def caracteristicas(new_password):
    if len(new_password) < 8:
        return False, "La contraseña debe tener al menos 8 caracteres."
    if len(new_password) > 16:
        return False, "La contraseña debe tener menos de 16 caracteres."
    if not any(char.isdigit() for char in new_password):
        return False, "La contraseña debe contener al menos un número."
    if not any(char.isupper() for char in new_password):
        return False, "La contraseña debe contener al menos una letra mayúscula."
    if not any(char.islower() for char in new_password):
        return False, "La contraseña debe contener al menos una letra minúscula."
    else:
        return True, "Contraseña válida."


nombres = ['Raymundo Barrera', 'Heidi Wagner', 'Mónica Rueda']
usuarios = ['rbarrera', 'hwagner', 'mrueda']
contraseñas = ['rbarrera', 'hwagner', 'mrueda']
roles = ['admin', 'user', 'user']
hashed_contraseñas = stauth.Hasher(contraseñas).generate()
credenciales = {
    'usernames': {
        usuarios[i]: {
            'name': nombres[i],
            'password': hashed_contraseñas[i],
            'role': roles[i]
        }
        for i in range(len(usuarios))
    }
}
