PRAGMA foreign_keys=ON;
CREATE TABLE products(id INTEGER PRIMARY KEY,name TEXT NOT NULL);
CREATE TABLE batches(id INTEGER PRIMARY KEY,product_id INTEGER REFERENCES products(id),code TEXT UNIQUE NOT NULL);
CREATE TABLE tests(id INTEGER PRIMARY KEY,product_id INTEGER REFERENCES products(id),name TEXT NOT NULL,unit TEXT NOT NULL,low REAL NOT NULL,high REAL NOT NULL,CHECK(low<=high),UNIQUE(product_id,name));
CREATE TABLE measurements(batch_id INTEGER REFERENCES batches(id),test_id INTEGER REFERENCES tests(id),value REAL NOT NULL,status TEXT NOT NULL CHECK(status IN ('Approved','In review','OOS')),PRIMARY KEY(batch_id,test_id));
INSERT INTO products VALUES(1,'Demo paracetamol tablets');
INSERT INTO batches VALUES(1,1,'B-DEMO-001'),(2,1,'B-DEMO-002'),(3,1,'B-DEMO-003');
INSERT INTO tests VALUES(1,1,'Assay','%',95,105),(2,1,'Dissolution','%',80,100),(3,1,'Impurities','%',0,0.5);
INSERT INTO measurements VALUES(1,1,99.4,'Approved'),(1,2,96.1,'Approved'),(1,3,0.12,'Approved'),
 (2,1,92.1,'OOS'),(2,2,94,'Approved'),(2,3,0.2,'Approved'),(3,1,98.2,'Approved');
