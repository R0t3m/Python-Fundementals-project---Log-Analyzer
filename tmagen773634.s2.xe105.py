with open("/var/log/auth.log", "r") as file:
	content = file.readlines()
no_spaces = [space.strip() for space in content]
commands = [command.split(";")[-1] for command in no_spaces if "COMMAND=" in command]
executing_user = [user.split(":")[-2].strip() for user in no_spaces if "COMMAND=" in user]
timestamps = [time.split()[0] for time in content if "COMMAND=" in time]

print("This script will analyze the auth.log log file.")
print()
print("Commands executed by users on the system:")
logs = list(zip(timestamps, executing_user, commands))
for time, user, cmd in logs:
	print(f"{time} - user {user} executed the following command: {cmd}")
print()
print("-----------")
print()
print("User authentication changes:")
print()
print("1. Newly created user names:")
new_users = []
for user in no_spaces:
	if "new user" in user:
		parts = user.split(",")[0]
		name_part = parts.split("=")[-1]
		create_time = user.split()[0]
		new_users.append((create_time, "-", name_part))
for creation_date, dash, username in new_users:
	print(f"{creation_date} {dash} new user created: {username}")
print()
print("2. Deleted user names:")
deleted_users = []
for delete in no_spaces:
	if "delete user" in delete:
		user_name_part = delete.split()[-1]
		delete_time = delete.split()[0]
		deleted_users.append((delete_time, "-", user_name_part))
for time_deleted, dash, deleted_user in deleted_users:
	print(f"{time_deleted} {dash} a user has been removed: {user_name_part}")
print()
print("3. Password changes:")
changed_passwords = []
for password in no_spaces:
	if "password changed for" in password:
		user_change = password.split()[-1]
		change_time = password.split()[0]
		changed_passwords.append((change_time, "-", user_change))
for change_time, dash, changed_user in changed_passwords:
	print(f"{change_time} {dash} changed password for user {changed_user}")
print()
print("4. Users who used the 'su' command (switch to root):")
for time, user, cmd in logs:
	if cmd.strip().endswith("COMMAND=/usr/bin/su"):
		print(f"{time} - {user} used the su command!")
print()
print("5. Users who tried to run commands with sudo:")
not_sudo = []
for sudo in no_spaces:
	if "NOT in sudoers" in sudo:
		no_sudoer = sudo.split()[3]
		failed_command = sudo.split(";")[-1]
		print(f"ALERT! the user '{no_sudoer}' is not in sudoers group and tried to run the following command: {failed_command}")

