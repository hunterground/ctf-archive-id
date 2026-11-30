<?php

function sanitizeRequest() {
    $search = [" ", "-", "union", "select", "order"];

    foreach ($_GET as $key => $value) {
        $_GET[$key] = str_ireplace($search, "", $value);
    }

    foreach ($_POST as $key => $value) {
        $_POST[$key] = str_ireplace($search, "", $value);
    }
}
