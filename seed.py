import sqlite3

def seed_db(db_name='videos.db'):
    conn = sqlite3.connect(db_name)
    c = conn.cursor()

    # To prevent inserting duplicate data, we can check if the table is empty
    c.execute("SELECT COUNT(id) FROM videos")
    count = c.fetchone()[0]
    if count == 0:
        videos = [
            ('Big Buck Bunny', 'A large and lovable rabbit deals with three pesky rodents.', 'https://test-videos.co.uk/vids/bigbuckbunny/mp4/h264/360/Big_Buck_Bunny_360_10s_1MB.mp4'),
            ('Elephants Dream', 'Two people explore a strange and fantastical world.', 'https://test-videos.co.uk/vids/elephantsdream/mp4/h264/360/Elephants_Dream_360_10s_1MB.mp4'),
            ('Sintel', 'A lonely girl, Sintel, is on a quest to find a baby dragon she befriended.', 'https://test-videos.co.uk/vids/sintel/mp4/h264/360/Sintel_360_10s_1MB.mp4')
        ]
        c.executemany("INSERT INTO videos (title, description, url) VALUES (?,?,?)", videos)
        conn.commit()

    conn.close()

if __name__ == '__main__':
    seed_db()
