Based on the search function, I created a search endpoint but I later realized that a GET /jobs endpoint was needed instead.
So, I had to throw away the old function definition and update it according to the requirements.

Also, based on the tests alone, I understood that setting the city to lower case would help making Bangalore to bangalore and they both would work. But, it would not still treat bangalore and bengaluru different. So, I used the normalize_city function instead.

