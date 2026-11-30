<?php

require_once "inc/config.php";

if (isset($_GET["id"])){
    $sql = "SELECT * FROM capresObit where id = '".$_GET['id']."'";
    $result = $conn->query($sql);

    if ($result->num_rows > 0) {
        $row = $result->fetch_assoc();
        echo "<h1>Data Capres</h1>";
        echo "<p>Nomor: {$row['id']}</p>";
        echo "<p>Nama: {$row['nama']}</p>";
        echo "<p>Visi: {$row['visi']}</p>";
    } else {
        echo "<p>No record found for ID: {$row['id']}</p>";
    }
} else {
    echo "<p>No ID specified.</p>";
}

$conn->close();
?>