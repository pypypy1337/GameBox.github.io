from flask import Flask, render_template, send_file

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/main')
def main():
    return render_template('main.html')

@app.route('/aboutus')
def aboutus():
    return render_template('aboutus.html')

@app.route('/cart')
def cart():
    return render_template('cart.html')

@app.route('/catalog/playstation')
def catalog_playstation():
    return render_template('catalog_playstation.html')


@app.route('/catalog/xbox')
def catalog_xbox():
    return render_template('catalog_xbox.html')


@app.route('/catalog/nintendo')
def catalog_nintendo():
    return render_template('catalog_nintendo.html')


@app.route('/images/playstation-logo')
def playstation_logo():
    # Используем переданный пользователем файл с логотипом PlayStation
    return send_file(
        r'C:\Users\Богдан\.cursor\projects\d-Programming-site\assets\c__Users________AppData_Roaming_Cursor_User_workspaceStorage_79a436777f5231c65fd1b6eab094fe30_images_image-ad4201bb-391d-415f-8c0b-54051a960b41.png',
        mimetype='image/png'
    )


@app.route('/images/xbox-logo')
def xbox_logo():
    # Используем переданный пользователем файл с логотипом Xbox
    return send_file(
        r'C:\Users\Богдан\.cursor\projects\d-Programming-site\assets\c__Users________AppData_Roaming_Cursor_User_workspaceStorage_79a436777f5231c65fd1b6eab094fe30_images_image-2c6aea5d-44f8-4fda-a5a1-f8570c0d861d.png',
        mimetype='image/png'
    )


@app.route('/images/nintendo-logo')
def nintendo_logo():
    # Используем переданный пользователем файл с логотипом Nintendo
    return send_file(
        r'C:\Users\Богдан\.cursor\projects\d-Programming-site\assets\c__Users________AppData_Roaming_Cursor_User_workspaceStorage_79a436777f5231c65fd1b6eab094fe30_images_image-3cfbff25-a3fb-4935-93a5-544d38347c5e.png',
        mimetype='image/png'
    )


@app.route('/images/ps5-standard')
def ps5_standard_image():
    # Используем переданный пользователем файл с фото PS5 Standard
    return send_file(
        r'C:\Users\Богдан\.cursor\projects\d-Programming-site\assets\c__Users________AppData_Roaming_Cursor_User_workspaceStorage_79a436777f5231c65fd1b6eab094fe30_images_image-0439df89-6145-4493-9ee8-212b8c300f8b.png',
        mimetype='image/png'
    )


@app.route('/images/ps5-digital')
def ps5_digital_image():
    # Используем переданный пользователем файл с фото PS5 Digital
    return send_file(
        r'C:\Users\Богдан\.cursor\projects\d-Programming-site\assets\c__Users________AppData_Roaming_Cursor_User_workspaceStorage_79a436777f5231c65fd1b6eab094fe30_images_image-5581bd8a-6471-4720-ae55-1ea0c0c7c1f9.png',
        mimetype='image/png'
    )


@app.route('/images/dualsense')
def dualsense_image():
    # Используем переданный пользователем файл с фото DualSense
    return send_file(
        r'C:\Users\Богдан\.cursor\projects\d-Programming-site\assets\c__Users________AppData_Roaming_Cursor_User_workspaceStorage_79a436777f5231c65fd1b6eab094fe30_images_image-3f867d6c-e634-4f7a-9a8b-cfbb4c33a53d.png',
        mimetype='image/png'
    )


@app.route('/images/horizon')
def horizon_image():
    # Используем переданный пользователем файл с обложкой Horizon Forbidden West
    return send_file(
        r'C:\Users\Богдан\.cursor\projects\d-Programming-site\assets\c__Users________AppData_Roaming_Cursor_User_workspaceStorage_79a436777f5231c65fd1b6eab094fe30_images_image-6c57c477-fb7b-4da4-84b2-cc31b5cd364e.png',
        mimetype='image/png'
    )


@app.route('/images/ps4-slim')
def ps4_slim_image():
    # Используем переданный пользователем файл с фото PS4 Slim
    return send_file(
        r'C:\Users\Богдан\.cursor\projects\d-Programming-site\assets\c__Users________AppData_Roaming_Cursor_User_workspaceStorage_79a436777f5231c65fd1b6eab094fe30_images_image-390c60aa-57c0-457c-b83f-160b08875f33.png',
        mimetype='image/png'
    )


@app.route('/images/ps3')
def ps3_image():
    # Используем переданный пользователем файл с фото PS3 Super Slim
    return send_file(
        r'C:\Users\Богдан\.cursor\projects\d-Programming-site\assets\c__Users________AppData_Roaming_Cursor_User_workspaceStorage_79a436777f5231c65fd1b6eab094fe30_images_image-d4f5c819-b9be-4700-8379-58b72e719638.png',
        mimetype='image/png'
    )


@app.route('/images/xbox-series-x')
def xbox_series_x_image():
    # Используем переданный пользователем файл с фото Xbox Series X
    return send_file(
        r'C:\Users\Богдан\.cursor\projects\d-Programming-site\assets\c__Users________AppData_Roaming_Cursor_User_workspaceStorage_79a436777f5231c65fd1b6eab094fe30_images_image-826a9304-5095-4da3-96db-67e1939d7394.png',
        mimetype='image/png'
    )


@app.route('/images/xbox-series-s')
def xbox_series_s_image():
    # Используем переданный пользователем файл с фото Xbox Series S
    return send_file(
        r'C:\Users\Богдан\.cursor\projects\d-Programming-site\assets\c__Users________AppData_Roaming_Cursor_User_workspaceStorage_79a436777f5231c65fd1b6eab094fe30_images_image-208c5afa-1642-4eb6-bd95-db4e25053fb0.png',
        mimetype='image/png'
    )


@app.route('/images/xbox-one-s')
def xbox_one_s_image():
    # Используем переданный пользователем файл с фото Xbox One S 1TB
    return send_file(
        r'C:\Users\Богдан\.cursor\projects\d-Programming-site\assets\c__Users________AppData_Roaming_Cursor_User_workspaceStorage_79a436777f5231c65fd1b6eab094fe30_images_image-e6e7343b-7512-4229-a15a-e328d07323bb.png',
        mimetype='image/png'
    )


@app.route('/images/xbox-controller')
def xbox_controller_image():
    # Используем переданный пользователем файл с фото беспроводного геймпада Xbox
    return send_file(
        r'C:\Users\Богдан\.cursor\projects\d-Programming-site\assets\c__Users________AppData_Roaming_Cursor_User_workspaceStorage_79a436777f5231c65fd1b6eab094fe30_images_image-a2c538f2-eb6a-4d46-8a17-2d9b7b6e1748.png',
        mimetype='image/png'
    )


@app.route('/images/xbox-game-pass')
def xbox_game_pass_image():
    # Используем переданный пользователем файл с фото Xbox Game Pass Ultimate
    return send_file(
        r'C:\Users\Богдан\.cursor\projects\d-Programming-site\assets\c__Users________AppData_Roaming_Cursor_User_workspaceStorage_79a436777f5231c65fd1b6eab094fe30_images_image-cbdff2a3-4859-4474-bf94-f55a1eb65ac4.png',
        mimetype='image/png'
    )


@app.route('/images/forza-horizon-5')
def forza_horizon_5_image():
    # Используем переданный пользователем файл с фото Forza Horizon
    return send_file(
        r'C:\Users\Богдан\.cursor\projects\d-Programming-site\assets\c__Users________AppData_Roaming_Cursor_User_workspaceStorage_79a436777f5231c65fd1b6eab094fe30_images_image-0bffb628-8324-4495-a97d-39f2ed99b345.png',
        mimetype='image/png'
    )


@app.route('/images/nintendo-switch-oled')
def nintendo_switch_oled_image():
    # Используем переданный пользователем файл с фото Nintendo Switch OLED
    return send_file(
        r'C:\Users\Богдан\.cursor\projects\d-Programming-site\assets\c__Users________AppData_Roaming_Cursor_User_workspaceStorage_79a436777f5231c65fd1b6eab094fe30_images_image-9f0fe886-0c2f-4832-abeb-298136bd2c4e.png',
        mimetype='image/png'
    )


@app.route('/images/nintendo-switch')
def nintendo_switch_image():
    # Используем переданный пользователем файл с фото Nintendo Switch
    return send_file(
        r'C:\Users\Богдан\.cursor\projects\d-Programming-site\assets\c__Users________AppData_Roaming_Cursor_User_workspaceStorage_79a436777f5231c65fd1b6eab094fe30_images_image-a5b508f1-3da6-43e7-a69c-1224a071c9fa.png',
        mimetype='image/png'
    )


@app.route('/images/nintendo-switch-lite')
def nintendo_switch_lite_image():
    # Используем переданный пользователем файл с фото Nintendo Switch Lite
    return send_file(
        r'C:\Users\Богдан\.cursor\projects\d-Programming-site\assets\c__Users________AppData_Roaming_Cursor_User_workspaceStorage_79a436777f5231c65fd1b6eab094fe30_images_image-76198ea7-7d7e-46d0-91f1-4ecf61a46417.png',
        mimetype='image/png'
    )


@app.route('/images/joycon')
def joycon_image():
    # Используем переданный пользователем файл с фото Joy-Con (L/R)
    return send_file(
        r'C:\Users\Богдан\.cursor\projects\d-Programming-site\assets\c__Users________AppData_Roaming_Cursor_User_workspaceStorage_79a436777f5231c65fd1b6eab094fe30_images_image-3c0527a5-7326-4b2c-bd93-273ddacebf47.png',
        mimetype='image/png'
    )


@app.route('/images/nintendo-switch-pro-controller')
def nintendo_switch_pro_controller_image():
    # Используем переданный пользователем файл с фото Nintendo Switch Pro Controller
    return send_file(
        r'C:\Users\Богдан\.cursor\projects\d-Programming-site\assets\c__Users________AppData_Roaming_Cursor_User_workspaceStorage_79a436777f5231c65fd1b6eab094fe30_images_image-913ec561-7431-4345-acff-c5988f5d28e9.png',
        mimetype='image/png'
    )


@app.route('/images/super-mario-odyssey')
def super_mario_odyssey_image():
    # Используем переданный пользователем файл с фото Super Mario Odyssey
    return send_file(
        r'C:\Users\Богдан\.cursor\projects\d-Programming-site\assets\c__Users________AppData_Roaming_Cursor_User_workspaceStorage_79a436777f5231c65fd1b6eab094fe30_images_image-2fe9dfe9-df8b-4a9a-bb4d-cf98d2324211.png',
        mimetype='image/png'
    )

if __name__ == '__main__':
    app.run(debug=True)