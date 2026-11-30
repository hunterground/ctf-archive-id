<?php
$servername = "127.0.0.1";
$username = "obit";
$password = "61a444866df0bb357ed410746a67d2b9";
$database = "capresObit";

// Create connection
$conn = new mysqli($servername, $username, $password, $database);

// Check connection
if ($conn->connect_error) {
    die("Connection failed: " . $conn->connect_error);
}

require_once "waf.php";
sanitizeRequest();
