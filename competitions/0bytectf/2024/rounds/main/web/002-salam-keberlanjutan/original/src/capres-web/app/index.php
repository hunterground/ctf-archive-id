<?php

require_once "inc/config.php";

$sql = "SELECT * FROM capresObit";
$result = $conn->query($sql);

echo "<h3>Choose your next Obit President!</h3>";

if ($result->num_rows > 0) {
    while($row = $result->fetch_assoc()) {
        $id = $row["id"];
        echo $id . " - Nama: <a href='/capres.php?id=$id'>" . $row["nama"] . "</a> - Visi: " . $row["visi"]. "<br>";
    }
}

$conn->close();
?>

<br>
<br>
<img src="img/obit.jpg">
