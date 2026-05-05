import csv

with open("netflix.csv","r") as file:
    reader = csv.DictReader(file)

    filtered = []

    for row in reader:
        titles = row["Titles"]
        year = int(row["Year"])
        rating = int(row["Rating"].replace("+",""))
        imdb = float(row["IMDB_Rating"])

        if year>2005 and imdb>7:
            filtered.append(row)
        else:
            pass

with open("netflix.txt","w") as file:
    for movie in filtered:
        file.write(
            f"Name: {movie['Titles']}, Rating: {movie['Rating']}, IMDB: {movie['IMDB_Rating']}, Year: {movie['Year']}\n"
        )








