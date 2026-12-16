import frappe
from frappe.utils.password import update_password

def execute(new_password=None):
    # Fetch all active users, excluding Administrator and Guest
    users = frappe.get_all("User", filters={"enabled": 1, "name": ["not in", ["Administrator", "Guest"]]})

    if not new_password:
        frappe.throw("Pass the new password: bench --site <site> execute rndopsapp.resetPassword.execute --kwargs '{\"new_password\": \"...\"}'")

    for user in users:
        update_password(user.name, new_password)
        print(f"Password updated for: {user.name}")

    frappe.db.commit()


# bench --site prornd.local execute rndopsapp.resetPassword.execute



# db_name=$(cat sites/prornd.local/site_config.json | grep -oP '"db_name": "\K[^"]+')
# db_password=$(cat sites/prornd.local/site_config.json | grep -oP '"db_password": "\K[^"]+')

# mysqldump -u "$db_name" -p"$db_password" "$db_name" tabUser --where="name != 'Administrator'" > User.sql


# import
#  bench --site prornd.local mariadb < User.sql