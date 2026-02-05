# Neo4j Graph Database

Neo4j is a high-performance graph database that stores and queries data as nodes and relationships rather than tables. It provides ACID-compliant transactions, a flexible schema, and the Cypher query language for intuitive graph pattern matching. The codebase is organized into modules covering the core kernel, query execution engine, Bolt protocol server, HTTP API server, and storage engine. Neo4j can be used as an embedded database within Java applications or as a standalone server accessed via Bolt or HTTP protocols.

This project contains the Community Edition of Neo4j, licensed under GPL-3.0. The architecture includes a low-level kernel API for direct graph access, a high-level GraphDatabaseService API for application development, a Cypher query execution engine with parser and planner, schema management with indexes and constraints, transaction management with event listeners, security and authentication layers, and pluggable storage engines. The codebase supports multi-database management, stored procedures, and comprehensive monitoring capabilities.

## Creating Embedded Database with DatabaseManagementServiceBuilder

Create and manage embedded Neo4j database instances with full configuration control.

```java
import org.neo4j.dbms.api.DatabaseManagementService;
import org.neo4j.dbms.api.DatabaseManagementServiceBuilder;
import org.neo4j.graphdb.GraphDatabaseService;
import org.neo4j.configuration.GraphDatabaseSettings;
import java.nio.file.Path;

// Basic embedded database setup
DatabaseManagementService dbms = new DatabaseManagementServiceBuilder(
    Path.of("/path/to/database/directory"))
    .build();

try {
    // Get default database (named "neo4j")
    GraphDatabaseService db = dbms.database("neo4j");

    // Database is ready for transactions
    System.out.println("Database ready: " + db.databaseName());

} finally {
    // Always shutdown to release resources
    dbms.shutdown();
}

// Advanced configuration example
DatabaseManagementService configuredDbms = new DatabaseManagementServiceBuilder(
    Path.of("/var/neo4j/data"))
    .setConfig(GraphDatabaseSettings.pagecache_memory, "2G")
    .setConfig(GraphDatabaseSettings.transaction_timeout, Duration.ofSeconds(30))
    .loadPropertiesFromFile(Path.of("/etc/neo4j/neo4j.conf"))
    .addDatabaseListener(new DatabaseEventListener() {
        @Override
        public void databaseStart(DatabaseEventContext eventContext) {
            System.out.println("Database started: " + eventContext.getDatabaseName());
        }

        @Override
        public void databaseShutdown(DatabaseEventContext eventContext) {
            System.out.println("Database stopped: " + eventContext.getDatabaseName());
        }
    })
    .build();
```

## Creating and Querying Graph Data with Transaction API

Execute graph operations within ACID transactions using the programmatic Node and Relationship API.

```java
import org.neo4j.graphdb.*;

try (Transaction tx = db.beginTx()) {
    // Create nodes with labels
    Node alice = tx.createNode(Label.label("Person"));
    alice.setProperty("name", "Alice");
    alice.setProperty("age", 30);

    Node bob = tx.createNode(Label.label("Person"));
    bob.setProperty("name", "Bob");
    bob.setProperty("age", 35);

    Node company = tx.createNode(Label.label("Company"));
    company.setProperty("name", "Neo4j");
    company.setProperty("founded", 2007);

    // Create relationships
    Relationship aliceKnowsBob = alice.createRelationshipTo(
        bob, RelationshipType.withName("KNOWS"));
    aliceKnowsBob.setProperty("since", 2015);

    Relationship aliceWorksAt = alice.createRelationshipTo(
        company, RelationshipType.withName("WORKS_AT"));
    aliceWorksAt.setProperty("role", "Engineer");
    aliceWorksAt.setProperty("startDate", "2018-01-15");

    // Navigate graph programmatically
    for (Relationship rel : alice.getRelationships(Direction.OUTGOING)) {
        Node endNode = rel.getEndNode();
        System.out.println("Alice -> " +
            rel.getType().name() + " -> " +
            endNode.getProperty("name"));
    }

    // Must commit to persist changes
    tx.commit();
} catch (Exception e) {
    // Transaction auto-rolls back on exception
    System.err.println("Transaction failed: " + e.getMessage());
}

// Transaction with custom timeout
try (Transaction tx = db.beginTx(5, TimeUnit.SECONDS)) {
    Node node = tx.createNode(Label.label("TimeSensitive"));
    node.setProperty("data", "important");
    tx.commit();
}
```

## Executing Cypher Queries with Result Processing

Run Cypher queries to pattern-match and analyze graph data with comprehensive result handling.

```java
import org.neo4j.graphdb.Result;
import org.neo4j.graphdb.QueryExecutionException;
import java.util.Map;
import java.util.HashMap;

// Simple query execution within transaction
try (Transaction tx = db.beginTx()) {
    Result result = tx.execute(
        "MATCH (p:Person)-[:KNOWS]->(friend:Person) " +
        "WHERE p.name = $name " +
        "RETURN friend.name AS friendName, friend.age AS friendAge",
        Map.of("name", "Alice")
    );

    while (result.hasNext()) {
        Map<String, Object> row = result.next();
        System.out.println("Friend: " + row.get("friendName") +
                         ", Age: " + row.get("friendAge"));
    }

    // Query statistics
    System.out.println("Nodes created: " +
        result.getQueryStatistics().getNodesCreated());
    System.out.println("Relationships created: " +
        result.getQueryStatistics().getRelationshipsCreated());

    tx.commit();
}

// Transactional query with result transformation
String cypherQuery =
    "MATCH (c:Company)<-[:WORKS_AT]-(e:Person) " +
    "RETURN c.name AS company, collect(e.name) AS employees";

List<CompanyInfo> companies = db.executeTransactionally(
    cypherQuery,
    Map.of(), // empty parameters
    result -> {
        List<CompanyInfo> list = new ArrayList<>();
        while (result.hasNext()) {
            Map<String, Object> row = result.next();
            list.add(new CompanyInfo(
                (String) row.get("company"),
                (List<String>) row.get("employees")
            ));
        }
        return list;
    }
);

// Complex parameterized query with aggregation
try (Transaction tx = db.beginTx()) {
    String query =
        "MATCH (p:Person) " +
        "WHERE p.age >= $minAge AND p.age <= $maxAge " +
        "RETURN p.name AS name, " +
        "       p.age AS age, " +
        "       size((p)-[:KNOWS]->()) AS friendCount " +
        "ORDER BY friendCount DESC " +
        "LIMIT $limit";

    Result result = tx.execute(query, Map.of(
        "minAge", 25,
        "maxAge", 40,
        "limit", 10
    ));

    // Access specific columns
    List<String> names = result.columnAs("name").stream()
        .map(String.class::cast)
        .collect(Collectors.toList());

    tx.commit();
}

// Query with timeout
db.executeTransactionally(
    "MATCH (n) RETURN count(n) AS total",
    Map.of(),
    result -> {
        return result.next().get("total");
    },
    Duration.ofSeconds(10)
);
```

## Multi-Database Management Operations

Manage multiple databases within a single DBMS instance with full lifecycle control.

```java
import org.neo4j.dbms.api.DatabaseManagementService;
import org.neo4j.graphdb.config.Configuration;

DatabaseManagementService dbms = new DatabaseManagementServiceBuilder(
    Path.of("/var/neo4j")).build();

try {
    // Create additional databases
    dbms.createDatabase("users");
    dbms.createDatabase("analytics");

    // Create with custom settings
    Configuration dbConfig = Configuration.newBuilder()
        .set(GraphDatabaseSettings.cypher_hints_error, true)
        .build();
    dbms.createDatabase("production", dbConfig);

    // List all databases
    List<String> databases = dbms.listDatabases();
    System.out.println("Available databases: " + databases);
    // Output: [neo4j, system, users, analytics, production]

    // Access specific database
    GraphDatabaseService usersDb = dbms.database("users");
    try (Transaction tx = usersDb.beginTx()) {
        tx.createNode(Label.label("User"));
        tx.commit();
    }

    // Database lifecycle management
    dbms.shutdownDatabase("analytics");
    System.out.println("Analytics database stopped");

    dbms.startDatabase("analytics");
    System.out.println("Analytics database started");

    // Drop database (deletes all data)
    dbms.dropDatabase("analytics");

    // Transaction event listener for specific database
    dbms.registerTransactionEventListener("users", new TransactionEventListener<>() {
        @Override
        public Object beforeCommit(TransactionData data, Transaction tx,
                                  GraphDatabaseService db) {
            System.out.println("Committing transaction in users database");
            System.out.println("Created nodes: " +
                StreamSupport.stream(data.createdNodes().spliterator(), false).count());
            return null;
        }

        @Override
        public void afterCommit(TransactionData data, Object state,
                               GraphDatabaseService db) {
            System.out.println("Transaction committed successfully");
        }

        @Override
        public void afterRollback(TransactionData data, Object state,
                                 GraphDatabaseService db) {
            System.out.println("Transaction rolled back");
        }
    });

} finally {
    dbms.shutdown();
}
```

## Schema Management with Indexes and Constraints

Create and manage indexes and constraints to optimize queries and enforce data integrity.

```java
import org.neo4j.graphdb.schema.*;

try (Transaction tx = db.beginTx()) {
    Schema schema = tx.schema();

    // Create single-property index
    IndexDefinition nameIndex = schema.indexFor(Label.label("Person"))
        .on("name")
        .create();
    System.out.println("Created index: " + nameIndex.getName());

    // Create composite index
    schema.indexFor(Label.label("Person"))
        .on("firstName")
        .on("lastName")
        .create();

    // Create unique constraint (automatically creates index)
    schema.constraintFor(Label.label("User"))
        .assertPropertyIsUnique("email")
        .create();

    // Create node key constraint (unique + not null)
    schema.constraintFor(Label.label("Product"))
        .withName("product_sku_key")
        .assertPropertyIsNodeKey("sku")
        .create();

    // Create relationship index
    schema.indexFor(RelationshipType.withName("RATED"))
        .on("score")
        .on("timestamp")
        .create();

    tx.commit();
}

// Wait for indexes to come online
try (Transaction tx = db.beginTx()) {
    Schema schema = tx.schema();

    for (IndexDefinition index : schema.getIndexes(Label.label("Person"))) {
        schema.awaitIndexOnline(index, 10, TimeUnit.SECONDS);
        System.out.println("Index online: " + index.getName());

        // Check index state
        IndexState state = schema.getIndexState(index);
        System.out.println("State: " + state); // ONLINE, POPULATING, FAILED

        // Get index details
        System.out.println("Properties: " + index.getPropertyKeys());
        System.out.println("Type: " + index.getIndexType());
        System.out.println("Unique: " + index.isConstraintIndex());
    }

    tx.commit();
}

// List and manage constraints
try (Transaction tx = db.beginTx()) {
    Schema schema = tx.schema();

    // List all constraints
    for (ConstraintDefinition constraint : schema.getConstraints()) {
        System.out.println("Constraint: " + constraint.getName());
        System.out.println("Type: " + constraint.getConstraintType());
        System.out.println("Label: " + constraint.getLabel());
        System.out.println("Properties: " +
            constraint.getPropertyKeys());
    }

    // Drop constraint by name
    schema.getConstraintByName("product_sku_key").drop();

    // Drop all indexes for a label
    for (IndexDefinition index : schema.getIndexes(Label.label("OldLabel"))) {
        index.drop();
    }

    tx.commit();
}
```

## Node and Relationship Property Operations

Manipulate properties on graph entities with type-safe access and efficient batch operations.

```java
try (Transaction tx = db.beginTx()) {
    Node person = tx.createNode(Label.label("Person"));

    // Set various property types
    person.setProperty("name", "Alice Johnson");
    person.setProperty("age", 30);
    person.setProperty("salary", 75000.50);
    person.setProperty("active", true);
    person.setProperty("skills", new String[]{"Java", "Python", "Neo4j"});
    person.setProperty("ratings", new int[]{5, 4, 5, 5});
    person.setProperty("joinDate", LocalDate.of(2020, 3, 15).toString());

    // Read properties with defaults
    String name = (String) person.getProperty("name");
    int age = (int) person.getProperty("age", 0);
    String department = (String) person.getProperty("department", "Engineering");

    // Check property existence
    if (person.hasProperty("salary")) {
        System.out.println("Salary: " + person.getProperty("salary"));
    }

    // Get all properties
    Map<String, Object> allProps = person.getAllProperties();
    allProps.forEach((key, value) ->
        System.out.println(key + " = " + value)
    );

    // Get property keys
    for (String key : person.getPropertyKeys()) {
        Object value = person.getProperty(key);
        System.out.println(key + ": " + value.getClass().getSimpleName());
    }

    // Remove property
    Object removed = person.removeProperty("active");
    System.out.println("Removed value: " + removed);

    // Relationship properties work identically
    Node company = tx.createNode(Label.label("Company"));
    Relationship worksAt = person.createRelationshipTo(
        company, RelationshipType.withName("WORKS_AT"));
    worksAt.setProperty("since", 2020);
    worksAt.setProperty("position", "Senior Engineer");
    worksAt.setProperty("remote", true);

    // Navigate and access relationship properties
    for (Relationship rel : person.getRelationships(Direction.OUTGOING)) {
        System.out.println("Relationship type: " + rel.getType().name());
        System.out.println("Properties: " + rel.getAllProperties());
        System.out.println("Start: " + rel.getStartNode().getProperty("name"));
        System.out.println("End: " + rel.getEndNode().getProperty("name"));
    }

    tx.commit();
}
```

## Graph Traversal and Pattern Matching

Navigate complex graph structures using the traversal API with custom filtering and evaluation logic.

```java
import org.neo4j.graphdb.traversal.*;
import org.neo4j.graphdb.PathExpander;
import org.neo4j.graphdb.Path;

try (Transaction tx = db.beginTx()) {
    Node startNode = tx.findNode(Label.label("Person"), "name", "Alice");

    // Basic traversal - find all friends up to 3 hops away
    TraversalDescription td = tx.traversalDescription()
        .breadthFirst()
        .relationships(RelationshipType.withName("KNOWS"), Direction.OUTGOING)
        .evaluator(Evaluators.toDepth(3))
        .evaluator(Evaluators.excludeStartPosition());

    for (Path path : td.traverse(startNode)) {
        Node endNode = path.endNode();
        System.out.println("Friend at depth " + path.length() +
                         ": " + endNode.getProperty("name"));
    }

    // Advanced traversal with custom evaluator
    TraversalDescription advancedTd = tx.traversalDescription()
        .depthFirst()
        .relationships(RelationshipType.withName("KNOWS"))
        .relationships(RelationshipType.withName("WORKS_AT"))
        .evaluator(new Evaluator() {
            @Override
            public Evaluation evaluate(Path path) {
                Node node = path.endNode();

                // Stop at companies, include in results
                if (node.hasLabel(Label.label("Company"))) {
                    return Evaluation.INCLUDE_AND_PRUNE;
                }

                // Skip nodes over age 50
                if (node.hasProperty("age") &&
                    (int) node.getProperty("age") > 50) {
                    return Evaluation.EXCLUDE_AND_PRUNE;
                }

                // Continue for everyone else
                return Evaluation.EXCLUDE_AND_CONTINUE;
            }
        });

    for (Path path : advancedTd.traverse(startNode)) {
        System.out.println("Found company: " +
            path.endNode().getProperty("name"));
        System.out.println("Path: " + pathToString(path));
    }

    // Bidirectional traversal
    Node alice = tx.findNode(Label.label("Person"), "name", "Alice");
    Node bob = tx.findNode(Label.label("Person"), "name", "Bob");

    BidirectionalTraversalDescription bidirectional =
        tx.bidirectionalTraversalDescription()
        .mirroredSides(tx.traversalDescription()
            .breadthFirst()
            .relationships(RelationshipType.withName("KNOWS"))
            .evaluator(Evaluators.toDepth(4)));

    Path shortestPath = bidirectional.traverse(alice, bob)
        .iterator().next();
    System.out.println("Shortest path length: " + shortestPath.length());

    tx.commit();
}

// Helper method
private String pathToString(Path path) {
    StringBuilder sb = new StringBuilder();
    for (Node node : path.nodes()) {
        if (sb.length() > 0) sb.append(" -> ");
        sb.append(node.getProperty("name", "Unknown"));
    }
    return sb.toString();
}
```

## Label Operations and Node Lookup

Efficiently manage node labels and perform indexed lookups with filtering capabilities.

```java
try (Transaction tx = db.beginTx()) {
    Node person = tx.createNode();

    // Add multiple labels
    person.addLabel(Label.label("Person"));
    person.addLabel(Label.label("Employee"));
    person.addLabel(Label.label("Developer"));
    person.setProperty("name", "Alice");
    person.setProperty("employeeId", "EMP123");

    // Check labels
    if (person.hasLabel(Label.label("Developer"))) {
        System.out.println("Node is a Developer");
    }

    // Get all labels
    for (Label label : person.getLabels()) {
        System.out.println("Label: " + label.name());
    }

    // Remove label
    person.removeLabel(Label.label("Employee"));

    tx.commit();
}

// Find nodes by label and property (uses index if available)
try (Transaction tx = db.beginTx()) {
    // Find single node by unique property
    Node alice = tx.findNode(Label.label("Person"), "name", "Alice");
    if (alice != null) {
        System.out.println("Found: " + alice.getProperty("name"));
    }

    // Find all nodes with label and property value
    ResourceIterator<Node> developers = tx.findNodes(
        Label.label("Developer"),
        "skill",
        "Java"
    );
    while (developers.hasNext()) {
        Node dev = developers.next();
        System.out.println("Java developer: " + dev.getProperty("name"));
    }
    developers.close();

    // Find all nodes with specific label
    ResourceIterator<Node> allPersons = tx.findNodes(Label.label("Person"));
    try {
        while (allPersons.hasNext()) {
            Node person = allPersons.next();
            System.out.println("Person: " + person.getProperty("name"));
        }
    } finally {
        allPersons.close(); // Always close iterators
    }

    // Get all labels currently in use
    for (Label label : tx.getAllLabelsInUse()) {
        System.out.println("Label in use: " + label.name());
    }

    // Get all relationship types in use
    for (RelationshipType type : tx.getAllRelationshipTypesInUse()) {
        System.out.println("Relationship type: " + type.name());
    }

    tx.commit();
}
```

## Transaction Event Listeners for Audit and Validation

Monitor and react to transaction lifecycle events with access to all data changes before and after commit.

```java
import org.neo4j.graphdb.event.*;

// Audit logging listener
TransactionEventListener<Integer> auditListener = new TransactionEventListener<>() {

    @Override
    public Integer beforeCommit(TransactionData data, Transaction tx,
                               GraphDatabaseService db) throws Exception {
        int changeCount = 0;

        // Audit created nodes
        for (Node node : data.createdNodes()) {
            System.out.println("Creating node with labels: " +
                StreamSupport.stream(node.getLabels().spliterator(), false)
                    .map(Label::name)
                    .collect(Collectors.joining(", ")));
            changeCount++;
        }

        // Audit deleted nodes
        for (Node node : data.deletedNodes()) {
            System.out.println("Deleting node: " + node.getElementId());
            changeCount++;
        }

        // Audit property changes
        for (PropertyEntry<Node> entry : data.assignedNodeProperties()) {
            System.out.println("Node property changed: " +
                entry.key() + " = " + entry.value() +
                " (was: " + entry.previouslyCommittedValue() + ")");
            changeCount++;
        }

        // Audit relationship changes
        for (Relationship rel : data.createdRelationships()) {
            System.out.println("Created relationship: " +
                rel.getStartNode().getProperty("name", "?") +
                " -[:" + rel.getType().name() + "]-> " +
                rel.getEndNode().getProperty("name", "?"));
            changeCount++;
        }

        // Validate business rules
        for (Node node : data.createdNodes()) {
            if (node.hasLabel(Label.label("Person"))) {
                if (!node.hasProperty("name") || !node.hasProperty("email")) {
                    throw new IllegalStateException(
                        "Person nodes must have name and email");
                }
            }
        }

        // Return state to be passed to afterCommit
        return changeCount;
    }

    @Override
    public void afterCommit(TransactionData data, Integer changeCount,
                           GraphDatabaseService db) {
        System.out.println("Transaction committed successfully with " +
            changeCount + " changes");

        // Trigger external systems, send notifications, etc.
        if (changeCount > 0) {
            // notifyExternalSystem(data);
        }
    }

    @Override
    public void afterRollback(TransactionData data, Integer changeCount,
                             GraphDatabaseService db) {
        System.out.println("Transaction rolled back, " +
            changeCount + " changes discarded");
    }
};

// Register listener for specific database
dbms.registerTransactionEventListener("neo4j", auditListener);

// Test the listener
try (Transaction tx = db.beginTx()) {
    Node person = tx.createNode(Label.label("Person"));
    person.setProperty("name", "Bob");
    person.setProperty("email", "bob@example.com");
    tx.commit();
    // Listener will log: "Creating node with labels: Person"
    // "Node property changed: name = Bob (was: null)"
    // "Node property changed: email = bob@example.com (was: null)"
    // "Transaction committed successfully with 3 changes"
}

// Unregister when done
dbms.unregisterTransactionEventListener("neo4j", auditListener);
```

## Bolt Protocol Server Configuration

Configure and run the Bolt binary protocol server for remote client connections with custom connectors.

```java
import org.neo4j.bolt.BoltServer;
import org.neo4j.bolt.config.ConnectorConfiguration;
import org.neo4j.configuration.connectors.BoltConnector;
import org.neo4j.configuration.helpers.SocketAddress;

// Configure Bolt connector in server settings
Map<Setting<?>, Object> config = new HashMap<>();
config.put(BoltConnector.enabled, true);
config.put(BoltConnector.listen_address, new SocketAddress("0.0.0.0", 7687));
config.put(BoltConnector.advertised_address, new SocketAddress("localhost", 7687));
config.put(BoltConnector.thread_pool_min_size, 5);
config.put(BoltConnector.thread_pool_max_size, 400);

DatabaseManagementService dbms = new DatabaseManagementServiceBuilder(
    Path.of("/var/neo4j"))
    .setConfig(config)
    .build();

// Bolt server starts automatically with DBMS
// Clients can now connect using:
// bolt://localhost:7687

/*
Python client example:
from neo4j import GraphDatabase

driver = GraphDatabase.driver(
    "bolt://localhost:7687",
    auth=("neo4j", "password")
)

with driver.session(database="neo4j") as session:
    result = session.run(
        "MATCH (n:Person {name: $name}) RETURN n",
        name="Alice"
    )
    for record in result:
        print(record["n"]["age"])

driver.close()
*/

/*
Java client example using Neo4j Java Driver:
import org.neo4j.driver.*;

Driver driver = GraphDatabase.driver(
    "bolt://localhost:7687",
    AuthTokens.basic("neo4j", "password")
);

try (Session session = driver.session(
    SessionConfig.forDatabase("neo4j"))) {

    Result result = session.run(
        "MATCH (p:Person)-[:KNOWS]->(f:Person) " +
        "WHERE p.name = $name " +
        "RETURN f.name AS friend",
        Values.parameters("name", "Alice")
    );

    while (result.hasNext()) {
        Record record = result.next();
        System.out.println("Friend: " + record.get("friend").asString());
    }
}

driver.close();
*/
```

## HTTP REST API Query Execution

Execute Cypher queries over HTTP with transaction management and streaming results in JSON format.

```bash
# Start Neo4j server (Bolt and HTTP enabled by default)
bin/neo4j-admin server start

# Execute single Cypher statement
curl -X POST http://localhost:7474/db/neo4j/tx/commit \
  -H "Content-Type: application/json" \
  -H "Accept: application/json" \
  -u neo4j:password \
  -d '{
    "statements": [{
      "statement": "CREATE (n:Person {name: $name, age: $age}) RETURN n",
      "parameters": {
        "name": "Alice",
        "age": 30
      }
    }]
  }'

# Response:
# {
#   "results": [{
#     "columns": ["n"],
#     "data": [{
#       "row": [{
#         "name": "Alice",
#         "age": 30
#       }],
#       "meta": [{"id": 123, "type": "node", "labels": ["Person"]}]
#     }]
#   }],
#   "errors": []
# }

# Execute multiple statements in transaction
curl -X POST http://localhost:7474/db/neo4j/tx/commit \
  -H "Content-Type: application/json" \
  -u neo4j:password \
  -d '{
    "statements": [
      {
        "statement": "MATCH (n:Person) WHERE n.age > $minAge RETURN n.name, n.age",
        "parameters": {"minAge": 25}
      },
      {
        "statement": "MATCH (n:Person) RETURN count(n) AS total"
      }
    ]
  }'

# Open transaction, execute, then commit separately
# 1. Begin transaction
curl -X POST http://localhost:7474/db/neo4j/tx \
  -H "Content-Type: application/json" \
  -u neo4j:password \
  -d '{
    "statements": [{
      "statement": "CREATE (n:Person {name: $name}) RETURN id(n) AS id",
      "parameters": {"name": "Bob"}
    }]
  }'

# Response includes transaction URL:
# {
#   "commit": "http://localhost:7474/db/neo4j/tx/123/commit",
#   "transaction": {"expires": "..."},
#   "results": [...]
# }

# 2. Execute more statements in same transaction
curl -X POST http://localhost:7474/db/neo4j/tx/123 \
  -H "Content-Type: application/json" \
  -u neo4j:password \
  -d '{
    "statements": [{
      "statement": "MATCH (n:Person {name: $name}) SET n.verified = true",
      "parameters": {"name": "Bob"}
    }]
  }'

# 3. Commit transaction
curl -X POST http://localhost:7474/db/neo4j/tx/123/commit \
  -H "Content-Type: application/json" \
  -u neo4j:password

# Rollback transaction
curl -X DELETE http://localhost:7474/db/neo4j/tx/123 \
  -u neo4j:password
```

Neo4j excels at modeling and querying connected data where relationships are first-class citizens. Common use cases include social networks (friend recommendations, influence analysis), fraud detection (pattern matching across transaction networks), knowledge graphs (entity relationship mapping, semantic search), recommendation engines (collaborative filtering, path-based suggestions), network and IT operations (dependency analysis, impact assessment), and master data management (entity resolution, data lineage tracking). The graph model provides intuitive representation of real-world relationships and enables queries that would require complex joins in relational databases to be expressed naturally using pattern matching.

Integration patterns typically involve embedding Neo4j within Java applications using the DatabaseManagementServiceBuilder for full control, deploying as a standalone server accessed via Bolt protocol drivers available for Java, Python, JavaScript, .NET, Go and other languages, exposing the HTTP REST API for language-agnostic integration, implementing stored procedures in Java for complex graph algorithms and custom operations, or using transaction event listeners to synchronize with external systems and trigger workflows. Neo4j integrates well with data pipeline tools like Apache Kafka, analytical platforms like Apache Spark, and can serve as the graph layer in polyglot persistence architectures alongside relational and document databases.
