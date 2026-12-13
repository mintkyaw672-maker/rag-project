I have learnt that the model only scores based on the characters matching, not the logical sense behind.

First run from eval_retrieval.py with 
CHUNK_SIZE = 200, OVERLAP = 40, TOP_K = 3 -> hit rate = 2/2

Second run:
CHUNK_SIZE = 500, OVERLAP = 100, TOP_K = 3 -> hit rate = 0/2

Third run:
CHUNK_SIZE = 500, OVERLAP = 100, TOP_K = 5 -> hit rate = 1/2

	                                        k=3 	k=8
Key phrase in context, answered correctly	 3	     4
Phrase not in context, refused	             10	     8
Phrase not in context, but answered	         2	     3
Useful answers in total	                     4	     6 
Wrong answers	                             0	     1


CHUNK_SIZE = 500, OVERLAP = 100
k	Key phrase in context	Correct	Partly correct	Wrong	Refused
3	         3	                 4	        1	      0	       10
8	         4	                 5	        1	      0	        9
15	         5	                 5	        2	      2	        6
25	         7	                 8	        1	      1	        5