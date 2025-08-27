class Article:
    all = []

    def __init__(self, author, magazine, title):
        self.author = author
        self.magazine = magazine
        self._title = None
        self.title = title

        Article.all.append(self)
        author._articles.append(self)
        magazine._articles.append(self)

    @property
    def title(self):
        return self._title

    @title.setter
    def title(self, value):
        if self._title is None and isinstance(value, str) and 5 <= len(value) <= 50:
            self._title = value


class Author:
    def __init__(self, name):
        if not isinstance(name, str) or name.strip() == "":
            raise ValueError("Name must be a non-empty string")
        self._name = name.strip()
        self._articles = []

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        pass

    def articles(self):
        return self._articles

    def magazines(self):
        return list({a.magazine for a in self._articles})

    def add_article(self, magazine, title):
        return Article(self, magazine, title)

    def topic_areas(self):
        if not self._articles:
            return None
        return list({a.magazine.category for a in self._articles})


class Magazine:
    def __init__(self, name, category):
        self._name = None
        self._category = None
        self._articles = []
        self.name = name
        self.category = category

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if isinstance(value, str) and 2 <= len(value) <= 16:
            self._name = value

    @property
    def category(self):
        return self._category

    @category.setter
    def category(self, value):
        if isinstance(value, str) and value.strip():
            self._category = value.strip()

    def articles(self):
        return self._articles

    def contributors(self):
        return list({a.author for a in self._articles})

    def article_titles(self):
        if not self._articles:
            return None
        return [a.title for a in self._articles]

    def contributing_authors(self):
        author_counts = {}
        for a in self._articles:
            author_counts[a.author] = author_counts.get(a.author, 0) + 1
        result = [author for author, count in author_counts.items() if count > 2]
        return result if result else None
