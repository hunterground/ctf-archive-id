<?php
$host = 'db';
$dbname = 'music_db';
$username = 'root';
$password = 'toor';

// Create connection
$conn = new mysqli($host, $username, $password);

// Check connection
if ($conn->connect_error) {
    die("Connection failed: " . $conn->connect_error);
}

// Create database if not exists
$sql = "CREATE DATABASE IF NOT EXISTS $dbname";
if (!$conn->query($sql)) {
    die("Database creation failed: " . $conn->error);
}

// Select the database
$conn->select_db($dbname);

// Create table if not exists
$sql = "CREATE TABLE IF NOT EXISTS indonesian_pop_songs (
    id INTEGER PRIMARY KEY AUTO_INCREMENT,
    title TEXT NOT NULL,
    artist TEXT NOT NULL,
    year INTEGER NOT NULL,
    description TEXT
);";
if (!$conn->query($sql)) {
    die("Table creation failed: " . $conn->error);
}

// Insert data if table is empty
$sql = "SELECT COUNT(*) AS count FROM indonesian_pop_songs";
$result = $conn->query($sql);
$row = $result->fetch_assoc();

if ($row['count'] == 0) {
    $sql = "INSERT INTO indonesian_pop_songs (title, artist, year, description) VALUES
        ('Hanya Untukmu', 'Rizky Febian', 2024, 'A heartfelt ballad that showcases Rizky Febian\'s smooth vocals, blending traditional Indonesian influences with modern pop melodies. The song tells the story of unyielding love and commitment.'),
        ('Bersama Lagi', 'Tiara Andini', 2024, 'An uplifting pop anthem about reconciliation and rediscovering love after hardships. Tiara\'s signature bright and clear vocals shine through, creating an emotionally powerful tune with an infectious chorus.'),
        ('Langit Senja', 'Ardhito Pramono', 2024, 'A soothing, jazz-infused pop song that evokes a sense of nostalgia. Ardhito combines mellow guitar rhythms with poetic lyrics, painting a picture of peaceful sunsets and reminiscing about simpler times.'),
        ('Tak Pernah Cukup', 'Mahalini', 2024, 'A deeply emotional ballad that explores the feelings of inadequacy in a relationship. Mahalini’s raw vocal delivery adds a layer of sincerity to the touching lyrics.'),
        ('Sampai Kapan', 'Tulus', 2024, 'Tulus’ soulful voice carries this song, which contemplates the fleeting nature of time and love. Its subtle acoustic instrumentation blends well with the poignant lyrics, making it both reflective and calming.'),
        ('Terima Kasih', 'Yura Yunita', 2024, 'A vibrant and upbeat song about gratitude, embracing life’s challenges, and moving forward. Yura’s charismatic vocals paired with a lively pop beat create a feel-good track perfect for moments of celebration.'),
        ('Bintang di Hatimu', 'Afgan', 2024, 'This track merges electronic pop with Afgan\'s smooth R&B influences. It speaks about finding hope in the people we love, even during dark times, offering a comforting and optimistic message.'),
        ('Rindu Yang Terbaik', 'Marion Jola', 2024, 'With a rhythmic and tropical sound, Marion Jola delivers a playful yet emotional tune about longing and missing someone special. The track\'s catchy melody and Marion’s sultry voice make it a standout in the pop scene.'),
        ('Berkisah', 'Kunto Aji', 2024, 'A more introspective song, blending indie-pop and acoustic sounds. Kunto Aji sings about life’s journey, encouraging listeners to embrace their personal stories and struggles.'),
        ('Kembali Pulang', 'Isyana Sarasvati', 2024, 'A dramatic, orchestral pop piece where Isyana’s powerful vocals shine. The song talks about finding your way back home, both literally and metaphorically, after a long and arduous journey.');";

    if (!$conn->query($sql)) {
        die("Data insertion failed: " . $conn->error);
    }
}

// Function to fetch all songs
function fetch_songs($conn) {
    $sql = "SELECT * FROM indonesian_pop_songs";
    return $conn->query($sql);
}

// Function to fetch a specific song by id
function fetch_song($conn, $id) {
    $sql = "SELECT * FROM indonesian_pop_songs WHERE id = $id";
    return $conn->query($sql);
}
?>

