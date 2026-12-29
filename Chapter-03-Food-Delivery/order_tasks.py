def prepare_order(order_id):
    print(f"Preparing order #{order_id}")
    for item in range(1, order_id + 1):
        print(f"  order #{order_id}: item {item} ready")
