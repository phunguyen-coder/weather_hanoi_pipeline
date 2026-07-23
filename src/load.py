import pandas as pd
from sqlalchemy import create_engine, text
from sqlalchemy.dialects.postgresql import insert


def load_weather_upsert(df: pd.DataFrame, connection_string: str):
    if df.empty:
        print("Không có dữ liệu để load.")
        return

    try:
        engine = create_engine(connection_string)

        # Chuyển DataFrame thành danh sách các Dictionary để chèn vào SQL
        records = df.to_dict(orient="records")

        # Sử dụng kết nối (connection) để thực thi lệnh
        with engine.begin() as conn:
            for record in records:
                # Tạo câu lệnh INSERT cơ bản
                stmt = text(
                    """
                    INSERT INTO weather_daily (
                        date, city, temperature_max, temperature_min, precipitation, wind_speed_max
                    ) VALUES (
                        :date, :city, :temperature_max, :temperature_min, :precipitation, :wind_speed_max
                    )
                    ON CONFLICT (date) 
                    DO UPDATE SET 
                        city = EXCLUDED.city,
                        temperature_max = EXCLUDED.temperature_max,
                        temperature_min = EXCLUDED.temperature_min,
                        precipitation = EXCLUDED.precipitation,
                        wind_speed_max = EXCLUDED.wind_speed_max;
                """
                )

                # Thực thi câu lệnh với từng dòng dữ liệu
                conn.execute(stmt, record)

        print(
            f"Đã xử lý xong {len(df)} dòng (Thêm mới hoặc Cập nhật nếu trùng ngày)."
        )

    except Exception as e:
        print(f"Lỗi khi load dữ liệu: {e}")