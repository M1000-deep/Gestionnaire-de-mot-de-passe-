from os import path
from cryptography.fernet import Fernet, InvalidToken
from utils.hash_manager import read_key, encode_hash, valid_password


def read_file(username):
	with open(username + '.credentials', 'rb') as file:
		lines = file.read()
		return lines


def write_file(username, data):
	with open(username + '.credentials', 'wb') as file:
		file.write(data)


def encrypt_file(username, password):
	if not path.exists(username + '.credentials'):
		return False

	hash_value = read_key(username)
	if valid_password(hash_value, password):
		encoded_hash = encode_hash(hash_value)
		encryptor = Fernet(encoded_hash)
		lines = read_file(username)
		cipher = encryptor.encrypt(lines)
		write_file(username, cipher)
		return True
	return False


def show_data_file(username):
	if not path.exists(username + '.credentials'):
		print('Aucune donnée enregistrée.')
		return
	with open(username + '.credentials', 'r', encoding='utf-8') as file:
		lines = file.readlines()
		for line in lines:
			print(line, end='')


def decrypt_file(username, password):
	if not path.exists(username + '.credentials'):
		return False

	hash_value = read_key(username)
	if not valid_password(hash_value, password):
		return False

	encoded_hash = encode_hash(hash_value)
	decryptor = Fernet(encoded_hash)
	try:
		lines = read_file(username)
		data = decryptor.decrypt(lines)
	except (InvalidToken, ValueError, TypeError):
		return False

	write_file(username, data)
	return True
