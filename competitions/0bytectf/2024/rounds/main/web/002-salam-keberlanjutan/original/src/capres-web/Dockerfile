FROM ubuntu:20.04

# Set environment variables
ENV DEBIAN_FRONTEND=noninteractive

# Update and install necessary packages
RUN apt-get update && apt-get install -y \
    apache2 \
    php curl \
    libapache2-mod-php \
    php-mysql \
    mysql-server \
    && apt-get clean

# Enable Apache mod_rewrite
RUN a2enmod rewrite

# Copy the example database initialization script
COPY ./conf/init.sql /docker-entrypoint-initdb.d/
COPY ./conf/my.cnf /etc/mysql/conf.d/mysql.cnf

# Copy web file
COPY app/ /var/www/html/
RUN chown -R www-data:www-data /var/www/html/img/
RUN chmod 777 -R /var/www/html/img/

# Create a startup script to start MySQL and Apache2
COPY ./start.sh /start.sh
RUN chmod +x /start.sh

# Expose the necessary ports
EXPOSE 8001 33060

# Run the startup script
CMD ["/start.sh"]
