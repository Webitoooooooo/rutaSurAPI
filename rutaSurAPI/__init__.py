import pymysql

# Permite usar el conector puro Python PyMySQL como si fuera mysqlclient.
# Así el proyecto no requiere compilar librerías nativas de MySQL.
pymysql.install_as_MySQLdb()
