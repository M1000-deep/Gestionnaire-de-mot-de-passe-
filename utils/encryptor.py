from os import path
from cryptography.fernet import Fernet
from getpass import getpass
from utils.hash_manager import read_key, encode_hash, valid_password
from utils.file_manager import decrypt_file


def encrypt_data(username, password):
	hash_value = read_key(username)
	if valid_password(hash_value, password):
		service_name = input('Nom du service : ')
		username_service = input(f'Votre nom d’utilisateur pour {service_name} : ')
		pwd_service = getpass(prompt=f'Votre mot de passe pour {service_name} : ')

		encoded_hash = encode_hash(hash_value)
		encryptor = Fernet(encoded_hash)
		cipher = encryptor.encrypt(pwd_service.encode())
		store_credentials(username, password, service_name, username_service, cipher)
		return True
	return False


def store_credentials(username, password, service_name, username_service, cipher):
	if path.exists(username + '.credentials'):
		decrypt_file(username, password)
	with open(username + '.credentials', 'a', encoding='utf-8') as credentials:
		credentials.write(service_name + '\t' + username_service + '\t' + cipher.decode() + '\n')
		print('Vos données ont bien été enregistrées.')
