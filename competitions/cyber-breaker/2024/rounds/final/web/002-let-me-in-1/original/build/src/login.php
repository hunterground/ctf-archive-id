<?php

require "flag.php";

function login($username, $password)
{
    if ($username === "admin" && $password === "admin") {
        $key = bin2hex(openssl_random_pseudo_bytes(16));
        $auth = base64_encode(serialize([
            "username" => $username,
            "password" => $password,
            "key"      => $key
        ]));
        setcookie("auth", $auth, time() + 3600);
        return true;
    }
    return false;
}

if (isset($_POST["username"]) && isset($_POST["password"])) {
    if (login($_POST["username"], $_POST["password"])) {
        // Redirect to the main page after successful login
        header("Location: index.php");
        exit;
    } else {
        echo "<script>alert('Invalid username or password!'); window.location='login.php'</script>";
    }
} else {
    // Display the login form
    echo '
    <html>
    <head>
        <title>Login</title>
        <link rel="stylesheet" href="https://cdn.simplecss.org/simple.min.css">
    </head>
    <body>
        <center>
            <h1>Login</h1>
            <form method="post">
                Username: <input type="text" name="username"><br>
                Password: <input type="password" name="password"><br>
                <input type="submit" value="Login">
            </form>
        </center>
    </body>
    </html>';
}
