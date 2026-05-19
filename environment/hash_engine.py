import hashlib


class HashEngine:

    @staticmethod
    def generate_hash(x, y, step):

        raw = f"{x}-{y}-{step}".encode()

        return hashlib.sha256(raw).hexdigest()

    @staticmethod
    def is_wall(hash_value):

        value = int(hash_value[:4], 16)

        return value % 7 < 3