"""
Method chaining lets you call multiple methods in a single line

"""

# Without method chaining
class TextEditor():
    def __init__(self, text):
        self.text = text

    def upper(self):
        self.text = self.text.upper()

    def add_exclamation(self):
        self.text = self.text + "!"


editor = TextEditor("haresh")
editor.upper()
editor.add_exclamation()
print(editor.text)


# With method chaining
class TextEditor():
    def __init__(self, text):
        self.text = text

    def upper(self):
        self.text = self.text.upper()
        return self

    def add_exclamation(self):
        self.text = self.text + "!"
        return self


editor = TextEditor("haresh")
editor.upper().add_exclamation()
print(editor.text)

# For method chaining, every method must return self at the end
# When a method returns self, it returns the object itself — 
# so you can immediately call another method on it.


# SQL query builder

class QueryBuilder:
    def __init__(self, table):
        self.table = table
        self._filters = []
        self._columns = "*"
        self._limit = None

    def select(self, columns):
        self._columns = columns
        return self

    def where(self, condition):
        self._filters.append(condition)
        return self

    def limit(self, n):
        self._limit = n
        return self

    def build(self):
        query = f"SELECT {self._columns} FROM {self.table}"
        if self._filters:
            query += " WHERE " + " AND ".join(self._filters)
        if self._limit:
            query += f" LIMIT {self._limit}"
        return query


# Method chaining in action!
query = (
    QueryBuilder("users")
    .select("name, email")
    .where("age > 18")
    .where("city = 'Mumbai'")
    .limit(10)
    .build()
)

print(query)
# SELECT name, email FROM users WHERE age > 18 AND city = 'Mumbai' LIMIT 10