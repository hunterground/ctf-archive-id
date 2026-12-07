<?php

class Product {
    public string $name;
    public float $price;

    public function __construct(string $name, float $price) {
        $this->name = $name;
        $this->price = $price;
    }
}

class Catalog {
    private array $products = [];

    public function addProduct(Product $product): void {
        $this->products[$product->name] = $product;
    }

    public function getProduct(string $name): ?Product {
        return $this->products[$name] ?? null;
    }
}

class Order {
    public Product $product;
    public int $quantity;

    public function __construct(Product $product, int $quantity) {
        $this->product = $product;
        $this->quantity = $quantity;
    }

    public function getTotal(): float {
        return $this->quantity * $this->product->price;
    }
}

class Payment {
    public function process(float $amount): bool {
        return $amount > 0 ?? false;
    }
}

class Invoice {
    const string GIFT = "Gift";

    public static function print(Order $order, float $amountPaid): void {
        $total = $order->getTotal();

        if ($order->product->name === Invoice::GIFT) {
          $gift = getenv("FLAG");
        }

        printf(
          "----- Invoice -----\n" .
          "Product: %s\n" .
          "Quantity: %d\n" .
          "Price per Unit: $%.2f\n" .
          "Total: $%.2f\n" .
          "Amount Paid: $%.2f\n" .
          "Gift: %s\n" .
          "-------------------\n",
          $order->product->name,
          $order->quantity,
          $order->product->price,
          $total,
          $amountPaid,
          $gift ?? "N/A"
        );
    }
}

$catalog = new Catalog();
$catalog->addProduct(new Product("Countach LPI 800-4", 1e99));
$catalog->addProduct(new Product("Temerario", 1e88));
$catalog->addProduct(new Product("Urus", 1e77));
$catalog->addProduct(new Product("Gift", 9e99));

// user meta-data
$datas = (object) [
  "username" => "Bob",
  "balance" => 1000,
  "product_name" => $_POST["product_name"] ?? "Gift",
  "product_qty" => $_POST["product_qty"] ?? 1
];

$product = $catalog->getProduct($datas->product_name);
if ($product !== null) {
    $order = new Order($product, $datas->product_qty);

    $amountPaid = $datas->balance - $order->getTotal();
    if ((new Payment())->process($amountPaid)) {
        Invoice::print($order, $amountPaid);
  } else {
      echo "Nice try, {$datas->username} !!";
    }
} else {
    echo "Product not found in catalog.\n";
}

