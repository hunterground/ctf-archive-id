FROM ruby:3.0.5

WORKDIR /app

COPY Gemfile Gemfile.lock /app/

RUN bundle install

COPY . /app

RUN mkdir /secret && \
    mv /app/flag.txt /secret/flag_for_youuuu

EXPOSE 4567

CMD ["ruby", "app.rb"]
