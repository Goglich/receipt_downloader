def converter(hex_data, output_filename):
    """
    Преобразует hex-данные в файл

    Args:
        hex_data (bytes или str): Данные в hex-формате (bytes или string)
        output_filename (str): Имя выходного файла
    """
    if isinstance(hex_data, bytes):
        # Если данные уже в bytes, просто записываем в файл
        binary_data = hex_data
    else:
        # Если это строка, преобразуем из hex
        hex_string = hex_data.replace(' ', '').replace('\n', '').replace('\r', '')
        binary_data = bytes.fromhex(hex_string)

    with open(output_filename, 'wb') as file:
        file.write(binary_data)

    print(f"Файл '{output_filename}' успешно создан")