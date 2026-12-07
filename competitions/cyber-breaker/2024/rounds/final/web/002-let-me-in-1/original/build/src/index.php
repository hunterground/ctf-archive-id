<?php

require "flag.php";

$secret = bin2hex(openssl_random_pseudo_bytes(32));

function handleAuth()
{
    $data = unserialize(base64_decode($_COOKIE["auth"]));
    echo "<p>";

    if ($data["username"] === "admin") {
        if ($secret == $data["key"]) {
            global $flag;
            echo "Hello admin! Here is your flag: $flag";
        } else {
            echo "You are admin but no flag for you!";
        }
    } else {
        echo "You are not admin!";
    }

    echo "</p>";
}

// Check if the user is logged in by checking the auth cookie
if (!isset($_COOKIE["auth"])) {
    header("Location: login.php"); // Redirect to login page if no auth cookie
    exit;
}

?>
<html>
<head>
    <title>Let Me In!!!!</title>
    <link rel="stylesheet" href="https://cdn.simplecss.org/simple.min.css">
</head>
<body>
    <center>
        <h1>Let Me In!!!!</h1>
        <img src="https://j.gifs.com/zvkxm2.gif" style="margin-bottom: 20px;" />
<?php

// Display the authenticated content
handleAuth();

?>
    </center>
</body>
</html>
