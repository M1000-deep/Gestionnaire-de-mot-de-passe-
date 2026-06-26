from os import path
from cryptography.fernet import Fernet
from utils.hash_manager import read_key, encode_hash, valid_password
import pyperclip as pc


def get_cipher(username, service_name):
	if not path.exists(username + '.credentials'):
		return False
	with open(username + '.credentials', 'r', encoding='utf-8') as credentials:
		line = credentials.readline()
		while line:
			data = line.split('\t')
			if data[0] == service_name:
				return data[2]
			line = credentials.readline()
		return False


def decrypt_cipher(username, password):
	hash_value = read_key(username)
	if valid_password(hash_value, password):
		service_name = input('Nom du service : ')
		pwd_encrypted = get_cipher(username, service_name)

		encoded_hash = encode_hash(hash_value)
		decryptor = Fernet(encoded_hash)

		if pwd_encrypted:
			pwd_encrypted = pwd_encrypted.encode()
			pwd_decrypted = decryptor.decrypt(pwd_encrypted)
			pwd_decrypted = pwd_decrypted.decode()
			pc.copy(pwd_decrypted)
			return pwd_decrypted
		return False
