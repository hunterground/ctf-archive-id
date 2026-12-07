<?php
include 'db.php';

if (isset($_GET['id'])) {
    $id = $_GET['id'];

    // Fetch the song details
    $result = fetch_song($conn, $id);

    if ($result->num_rows > 0) {
        $song = $result->fetch_assoc();
    } else {
        die("Song not found.");
    }
} else {
    header('Location: index.php');
    die();
}
?>

<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Song Details</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 20px; }
        .song-details { border: 1px solid #ddd; padding: 20px; border-radius: 5px; }
        h1 { margin-top: 0; }
    </style>
</head>
<body>
    <div class="song-details">
        <h1><?php echo htmlspecialchars($song['title']); ?></h1>
        <p><strong>Artist:</strong> <?php echo htmlspecialchars($song['artist']); ?></p>
        <p><strong>Year:</strong> <?php echo htmlspecialchars($song['year']); ?></p>
        <p><strong>Description:</strong> <?php echo htmlspecialchars($song['description']); ?></p>
        <a href="index.php">Back to list</a>
    </div>
</body>
</html>

