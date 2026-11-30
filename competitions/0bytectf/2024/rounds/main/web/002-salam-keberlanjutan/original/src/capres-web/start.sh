#!/bin/bash

# Start MySQL service
service mysql start

# Initialize the example database if it doesn't exist
if [ ! -d "/var/lib/mysql/exampledb" ]; then
    echo "Initializing example database..."
    mysql -uroot -p$MYSQL_ROOT_PASSWORD -e "CREATE USER IF NOT EXISTS '$MYSQL_USER'@'localhost' IDENTIFIED BY '$MYSQL_PASSWORD';"

    mysql -uroot -p$MYSQL_ROOT_PASSWORD -e "ALTER USER 'root'@'localhost' IDENTIFIED WITH mysql_native_password BY '$MYSQL_ROOT_PASSWORD';"
    mysql -uroot -p$MYSQL_ROOT_PASSWORD -e "ALTER USER '$MYSQL_USER'@'localhost' IDENTIFIED WITH mysql_native_password BY '$MYSQL_PASSWORD';"

    mysql -uroot -p$MYSQL_ROOT_PASSWORD -e "GRANT ALL PRIVILEGES ON $MYSQL_DATABASE.* TO 'root'@'localhost';"
    mysql -uroot -p$MYSQL_ROOT_PASSWORD -e "GRANT ALL PRIVILEGES ON $MYSQL_DATABASE.* TO '$MYSQL_USER'@'localhost';"

    mysql -uroot -p$MYSQL_ROOT_PASSWORD -e "GRANT FILE ON *.* TO 'obit'@'localhost';"
    mysql -uroot -p$MYSQL_ROOT_PASSWORD -e "FLUSH PRIVILEGES;"

    mysql -uroot -p$MYSQL_ROOT_PASSWORD < /docker-entrypoint-initdb.d/init.sql
fi

rm /var/www/html/index.html

# Start Apache2 service
apache2ctl -D FOREGROUND &

while true;
  do
    chmod 777 -R /var/www/html/img/ && cp /var/www/html/img-bak/*  /var/www/html/img/
    sleep 1
  done &

wait
