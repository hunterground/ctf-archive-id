# Use the official PHP image with Apache
FROM php:8.2-apache

# Install MySQL client to interact with the database
RUN rm -rf /var/lib/apt/lists/* && \
  docker-php-ext-install mysqli

# Copy the application source code to the container
COPY src/ /var/www/html/

# Set the working directory
WORKDIR /var/www/html/

RUN echo "CBC2024{226eac88e9897706dba297aaa95db0e3}" | tee /flag-$(cat /dev/urandom | fold -w 32 | head -n 1 | md5sum | cut -f1 -d' ').txt

RUN usermod -u 999 www-data && \
  groupmod -g 999 www-data

# Expose port 80
EXPOSE 80

# Start the Apache server
CMD ["apache2-foreground"]
