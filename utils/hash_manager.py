from argon2 import PasswordHasher
import base64


def generate_hash(username, password):
	hash_value = PasswordHasher().hash(password)
	print(f'Vous êtes enregistré(e) ! La clé pour {username} a bien été créée.')
	print('Redémarrez le programme pour continuer.')
	return hash_value


def encode_hash(hash_value):
	encoded_hash = hash_value.encode()
	encoded_hash = base64.urlsafe_b64encode(encoded_hash[:32])
	return encoded_hash


def store_key(username, key):
	with open(username + '.key', 'w', encoding='utf-8') as master_pwd:
		master_pwd.write(key)


def read_key(username):
	with open(username + '.key', 'r', encoding='utf-8') as master_pwd:
		key = master_pwd.read()
	return key


def valid_password(hash_value, password):
	try:
		PasswordHasher().verify(hash_value, password)
		return True
	except Exception:
		return False
