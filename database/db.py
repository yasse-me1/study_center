import asyncpg
from config import config

class Database:
    def __init__(self):
        self.pool = None

    async def connect(self):
        self.pool = await asyncpg.create_pool(
            host=config.DB_HOST,
            port=config.DB_PORT,
            database=config.DB_NAME,
            user=config.DB_USER,
            password=config.DB_PASSWORD
        )

    async def add_user(self, telegram_id, full_name, phone=None):
        query = """
        INSERT INTO users (telegram_id, full_name, phone)
        VALUES ($1, $2, $3)
        ON CONFLICT (telegram_id) DO NOTHING
        """
        await self.pool.execute(query, telegram_id, full_name, phone)

    async def user_exists(self, telegram_id):
        query = "SELECT EXISTS(SELECT 1 FROM users WHERE telegram_id=$1)"
        return await self.pool.fetchval(query, telegram_id)
    
    async def get_users(self):
        query = "SELECT telegram_id, full_name, role FROM users ORDER BY id"
        return await self.pool.fetch(query)

    async def get_user_by_telegram_id(self, telegram_id):
        query = "SELECT * FROM users WHERE telegram_id = $1"
        return await self.pool.fetchrow(query, telegram_id)
    
    async def get_user_id_by_telegram_id(self, telegram_id):
        query = "SELECT id FROM users WHERE telegram_id=$1"
        return await self.pool.fetchval(query, telegram_id)

    async def get_user_role(self, telegram_id):
        query = "SELECT role FROM users WHERE telegram_id = $1"
        return await self.pool.fetchval(query, telegram_id)

    async def set_user_role(self, telegram_id, role):
        query = "UPDATE users SET role=$1 WHERE telegram_id=$2"
        await self.pool.execute(query, role, telegram_id)

    async def add_course(self, name, price, description):
        query = """
        INSERT INTO courses (name, price, description)
        VALUES($1, $2, $3)
        """
        await self.pool.execute(query, name, price, description)

    async def get_courses(self):
        query = "SELECT * FROM courses WHERE is_active=True"
        return await self.pool.fetch(query)
    
    async def get_course(self, course_id):
        query = "SELECT name,price,description FROM courses WHERE id=$1"
        return await self.pool.fetchrow(query , course_id)

    async def delete_course(self, course_id):
        query = "DELETE FROM courses WHERE id=$1"
        await self.pool.execute(query, course_id)

    async def create_order(self, user_id):
        query = "INSERT INTO course_orders (user_id) VALUES ($1) RETURNING id"
        return await self.pool.fetchval(query, user_id)

    async def add_order_item(self, order_id, product_id, quantity):
        query = """
        INSERT INTO course_items (order_id, product_id, quantity)
        VALUES ($1, $2, $3)
        """
        await self.pool.execute(query, order_id, product_id, quantity)
