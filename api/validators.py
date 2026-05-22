def validate_barang(data):
    errors = []
    if not data.get("nama"):
        errors.append("nama wajib diisi")
    if data.get("harga") is None:
        errors.append("harga wajib diisi")
    elif not isinstance(data.get("harga"), int) or data["harga"] < 0:
        errors.append("harga harus berupa angka positif")
    return errors
