from utils.user_manager import *
from utils.hash_manager import generate_hash, store_key
from utils.encryptor import encrypt_data
from utils.decryptor import decrypt_cipher
from utils.file_manager import encrypt_file, decrypt_file, show_data_file


def menu_1():
	while True:
		try:
			choice = int(input('''
		Options
		----------------------------------------------------------------------
		1. Nouvel utilisateur : créer un mot de passe maître
		2. Utilisateur enregistré : se connecter
		3. Quitter
		----------------------------------------------------------------------
		Votre choix : '''))
		except ValueError:
			print('Entrée invalide. Veuillez saisir un numéro.')
			continue

		if choice == 1:
			print(f'Votre choix est : {choice} | ------ENREGISTREMENT------')
		elif choice == 2:
			print(f'Votre choix est : {choice} | ------CONNEXION------')
		elif choice == 3:
			print(f'Votre choix est : {choice} | ------AU REVOIR !------')
		else:
			print(f'Votre choix est : {choice} | ------CHOIX INVALIDE------')
			continue

		return choice


def menu_2():
	while True:
		try:
			choice = int(input('''
		Options
		----------------------------------------------------------------------
		1. Chiffrer des mots de passe
		2. Voir mes données
		3. Déchiffrer un mot de passe
		4. Quitter
		----------------------------------------------------------------------
		Votre choix : '''))
		except ValueError:
			print('Entrée invalide. Veuillez saisir un numéro.')
			continue

		if choice == 1:
			print(f'Votre choix est : {choice} | ------CHIFFREMENT------')
		elif choice == 2:
			print(f'Votre choix est : {choice} | ------AFFICHAGE------')
		elif choice == 3:
			print(f'Votre choix est : {choice} | ------DÉCHIFFREMENT------')
		elif choice == 4:
			print(f'Votre choix est : {choice} | ------AU REVOIR !------')
		else:
			print(f'Votre choix est : {choice} | ------CHOIX INVALIDE------')
			continue

		return choice


def main():
	print('')
	print(15 * ' ', 25 * '*', 'GESTIONNAIRE DE MOTS DE PASSE', 27 * '*')
	choice_1 = menu_1()
	if choice_1 == 1:
		username, password = new_user()
		hash_value = generate_hash(username, password)
		store_key(username, hash_value)
	elif choice_1 == 2:
		username = input('Votre nom d’utilisateur : ')
		password = getpass(prompt='Votre mot de passe maître : ')
		if check_user(username, password):
			choice = menu_2()
			while choice != 4:
				if choice == 1:
					if encrypt_data(username, password):
						encrypt_file(username, password)
				elif choice == 2:
					if decrypt_file(username, password):
						show_data_file(username)
					else:
						print('Aucune donnée enregistrée pour le moment.')
					encrypt_file(username, password)
				elif choice == 3:
					if decrypt_file(username, password):
						pwd_decrypted = decrypt_cipher(username, password)
						if pwd_decrypted:
							print(pwd_decrypted, 'a été copié dans le presse-papiers.')
						else:
							print('Aucun service correspondant n’a été trouvé.')
						encrypt_file(username, password)
					else:
						print('Aucune donnée enregistrée pour le moment.')
				choice = menu_2()
			print('Au revoir !')
		else:
			print('Connexion refusée.')
	elif choice_1 == 3:
		print('Au revoir !')
	else:
		print('Choix invalide.')


if __name__ == '__main__':
	main()