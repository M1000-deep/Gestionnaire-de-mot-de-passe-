from os import path
from getpass import getpass
from utils.hash_manager import read_key, valid_password


def new_user():
	username = input('Votre nom d’utilisateur : ')
	while path.exists(username + '.key'):
		print('Ce nom d’utilisateur est déjà utilisé. Veuillez en choisir un autre.')
		username = input('Votre nom d’utilisateur : ')
	password = getpass(prompt='Votre mot de passe maître : ')
	return username, password


def check_user(username, password):
	if path.exists(username + '.key'):
		hash_value = read_key(username)
		if valid_password(hash_value, password):
			print(f'Utilisateur : {username} (mot de passe correct, vous êtes connecté).')
			return True
		print('Mot de passe incorrect.')
		return False
	print('Vous n’êtes pas encore inscrit.')
	return False
