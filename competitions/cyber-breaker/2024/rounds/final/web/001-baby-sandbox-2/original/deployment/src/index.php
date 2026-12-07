<?php

class Helper
{
    public string $file = '/tmp/sandbox';

    public function __construct() {}

    public function process(): void
    {
        echo file_get_contents($this->file);
    }
}

class Sandbox
{
    private string $uploadDir = '/tmp/sandbox';

    public function handleFileUpload(): void
    {
        if (isset($_FILES['file'])) {
            $this->processPharFile($_FILES['file']['tmp_name']);
        } else {
            echo "Invalid file upload.";
        }
    }

    private function processPharFile(string $filePath): void
    {
    try {
            $targetPath = $this->uploadDir . '/' . basename($filePath) . '.phar';
            move_uploaded_file($filePath, $targetPath);

            $phar = new Phar($targetPath);
            $phar->extractTo($this->uploadDir, null, true);

            $dataPath = $this->uploadDir . '/lol';
            if (file_exists($dataPath)) {
                $data = file_get_contents($dataPath);
                $unserializedData = unserialize($data);

                if ($unserializedData instanceof Helper) {
                    $unserializedData->process();
                } else {
                    echo "Invalid data in PHAR file.";
                }
            } else {
                echo "Data file not found in PHAR archive.";
            }
        } catch (Exception $e) {
            echo "Error processing PHAR file: " . $e->getMessage();
        }
    }
}

$app = new Sandbox();
$app->handleFileUpload();
