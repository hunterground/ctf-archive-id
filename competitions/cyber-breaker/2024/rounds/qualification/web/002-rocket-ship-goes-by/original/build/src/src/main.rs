#[macro_use]
extern crate rocket;

use rocket::figment::Figment;
use rocket::form::Form;
use rocket::http::{CookieJar, Status};
use rocket::response::Redirect;
use rocket::Config;
use rocket_download_response::DownloadResponse;
use rocket_dyn_templates::{context, Template};
use std::process::Command;
use std::{io::ErrorKind, path::Path};

const SECRET_KEY: &str = "3OoLKFSloZrwtfXeWnOQmR+lOcfmOA6f9Kj3e3HOHYc=";

#[derive(FromForm)]
struct LoginData {
    username: String,
    password: String,
}

#[post("/login", data = "<login_data>")]
fn login(cookies: &CookieJar<'_>, login_data: Form<LoginData>) -> Redirect {
    let correct_username = "guest";
    let correct_password = "guest";

    if login_data.username == correct_username && login_data.password == correct_password {
        cookies.add_private(("user", "guest"));
        Redirect::to(uri!(index))
    } else {
        Redirect::to(uri!(login_page))
    }
}

#[get("/")]
fn index(cookies: &CookieJar<'_>) -> Template {
    if let Some(cookie) = cookies.get_private("user") {
        Template::render("welcome", context! { user: cookie.value() })
    } else {
        Template::render("index", context! {})
    }
}

#[get("/login")]
fn login_page() -> Template {
    Template::render("login", context! {})
}

#[get("/logout")]
fn logout(cookies: &CookieJar<'_>) -> Redirect {
    cookies.remove_private("user");
    Redirect::to(uri!(index))
}

#[get("/view?<file>")]
async fn view_file(file: &str) -> Result<DownloadResponse, Status> {
    let file_path = format!("content/{}", file);
    if file_path.contains("flag") {
        Err(Status::Forbidden)
    } else {
        let path = Path::new(&file_path);
        DownloadResponse::from_file(path, None::<String>, None)
            .await
            .map_err(|err| {
                if err.kind() == ErrorKind::NotFound {
                    Status::NotFound
                } else {
                    Status::InternalServerError
                }
            })
    }
}

#[get("/wintheflag")]
fn get_flag(cookies: &CookieJar<'_>) -> Template {
    if let Some(cookie) = cookies.get_private("user") {
        if cookie.value() == "admin" {
            let flag = Command::new("cat")
                .arg("/flag.txt")
                .output()
                .expect("Failed to execute command");
            let flag = String::from_utf8(flag.stdout).unwrap();
            Template::render("flag", context! { flag: flag })
        } else {
            Template::render("flag", context! { flag: "Only admin can get the flag!"})
        }
    } else {
        Template::render("index", context! {})
    }
}

#[launch]
fn rocket() -> _ {
    let figment = Figment::from(Config::default())
        .merge(("secret_key", SECRET_KEY))
        .merge(("address", "0.0.0.0"));
    rocket::custom(figment)
        .mount(
            "/",
            routes![index, login, login_page, logout, view_file, get_flag],
        )
        .attach(Template::fairing())
}
