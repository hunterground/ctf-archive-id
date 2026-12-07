require 'sinatra'
require 'pdfkit'
require 'sqlite3'

# Initialize SQLite database
DB = SQLite3::Database.new('books.db')

PDFKit.configure do |config|
  config.wkhtmltopdf = './wkhtmltopdf'
end

not_found do
  erb :error404
end

error 500 do
  erb :error500
end

set :port, 4567
set :bind, '0.0.0.0'

# Routes
get '/' do
  books = DB.execute('SELECT * FROM books')
  erb :index, locals: { books: books }
end

get '/book' do
  book_id = params[:book_id]
  if book_id
    begin
      query = "SELECT * FROM books WHERE book_id = #{book_id}"
      book = DB.execute(query).first
      if book
        erb :book, locals: { book: book }
      else
        erb :error404
      end
    rescue Exception => e
      # puts e.message
      erb :error500
    end
  else
    redirect '/'
  end
end

get '/print' do
  book_id = params[:book_id]
  if book_id
    begin
      query = "SELECT * FROM books WHERE book_id = #{book_id}"
      book = DB.execute(query).first

      if book
        html = "<title>#{book[1]}.pdf</title><h1>#{book[1]}</h1>
        <h4>by #{book[5]}</h4>
        <p>#{book[4]}</p>"
        kit = PDFKit.new(html)
        pdf = kit.to_pdf
        headers 'Content-Type' => 'application/pdf',
                'Content-Disposition' => "inline; filename=#{book[1]}.pdf"
        pdf
      else
        erb :error404
      end
    rescue Exception => e
      # puts e.message
      erb :error500
    end
  else
    redirect '/'
  end
end