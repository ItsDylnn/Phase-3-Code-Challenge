from lib.classes.many_to_many import Author, Magazine, Article

a1 = Author("John Doe")
a2 = Author("Jane Smith")

m1 = Magazine("TechNews", "Technology")
m2 = Magazine("HealthMag", "Health")

ar1 = a1.add_article(m1, "AI in 2025")
ar2 = a1.add_article(m2, "Healthy Living")
ar3 = a2.add_article(m1, "Future of Robotics")
ar4 = a1.add_article(m1, "Tech for All")
ar5 = a1.add_article(m1, "AI and Ethics")

import ipdb; ipdb.set_trace()
