/*M!999999\- enable the sandbox mode */ 
-- MariaDB dump 10.19-11.7.2-MariaDB, for Win64 (AMD64)
--
-- Host: 127.0.0.1    Database: codekid
-- ------------------------------------------------------
-- Server version	11.7.2-MariaDB

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*M!100616 SET @OLD_NOTE_VERBOSITY=@@NOTE_VERBOSITY, NOTE_VERBOSITY=0 */;

--
-- Table structure for table `achievements`
--

DROP TABLE IF EXISTS `achievements`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `achievements` (
  `id` bigint(20) unsigned NOT NULL AUTO_INCREMENT,
  `name` varchar(255) NOT NULL,
  `description` text DEFAULT NULL,
  `icon` varchar(255) DEFAULT NULL,
  `criteria` varchar(255) DEFAULT NULL,
  `points` int(11) NOT NULL DEFAULT 0,
  `created_at` timestamp NULL DEFAULT NULL,
  `updated_at` timestamp NULL DEFAULT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=9 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `achievements`
--

LOCK TABLES `achievements` WRITE;
/*!40000 ALTER TABLE `achievements` DISABLE KEYS */;
INSERT INTO `achievements` VALUES
(1,'First Step','Completed your first coding mission',NULL,NULL,10,'2026-10-11 12:47:09','2026-10-11 12:47:09'),
(2,'Logic Thinker','Mastered conditional IF statements',NULL,NULL,20,'2026-10-11 12:47:09','2026-10-11 12:47:09'),
(3,'Loop Expert','Automated repetitive actions using loops',NULL,NULL,20,'2026-10-11 12:47:09','2026-10-11 12:47:09'),
(4,'Problem Solver','Solved 10 coding challenges',NULL,NULL,50,'2026-10-11 12:47:09','2026-10-11 12:47:09'),
(5,'Creative Creator','Built and published a custom project',NULL,NULL,30,'2026-10-11 12:47:09','2026-10-11 12:47:09'),
(6,'Code Explorer','Explored different programming modules',NULL,NULL,15,'2026-10-11 12:47:09','2026-10-11 12:47:09'),
(7,'Algorithm Master','Solved a Hard difficulty challenge',NULL,NULL,40,'2026-10-11 12:47:09','2026-10-11 12:47:09'),
(8,'Bug Hunter','Optimized and debugged code under block limits',NULL,NULL,25,'2026-10-11 12:47:09','2026-10-11 12:47:09');
/*!40000 ALTER TABLE `achievements` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `cache`
--

DROP TABLE IF EXISTS `cache`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `cache` (
  `key` varchar(255) NOT NULL,
  `value` mediumtext NOT NULL,
  `expiration` int(11) NOT NULL,
  PRIMARY KEY (`key`),
  KEY `cache_expiration_index` (`expiration`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `cache`
--

LOCK TABLES `cache` WRITE;
/*!40000 ALTER TABLE `cache` DISABLE KEYS */;
INSERT INTO `cache` VALUES
('laravel-cache-illuminate:queue:restart','i:1791458494;',2106818494),
('laravel-cache-login|127.0.0.1|nonexistent_test@codekid.test','i:1;',1793786304),
('laravel-cache-login|127.0.0.1|nonexistent_test@codekid.test:timer','i:1793786304;',1793786304);
/*!40000 ALTER TABLE `cache` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `cache_locks`
--

DROP TABLE IF EXISTS `cache_locks`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `cache_locks` (
  `key` varchar(255) NOT NULL,
  `owner` varchar(255) NOT NULL,
  `expiration` int(11) NOT NULL,
  PRIMARY KEY (`key`),
  KEY `cache_locks_expiration_index` (`expiration`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `cache_locks`
--

LOCK TABLES `cache_locks` WRITE;
/*!40000 ALTER TABLE `cache_locks` DISABLE KEYS */;
/*!40000 ALTER TABLE `cache_locks` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `certificates`
--

DROP TABLE IF EXISTS `certificates`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `certificates` (
  `id` bigint(20) unsigned NOT NULL AUTO_INCREMENT,
  `certificate_id` varchar(255) NOT NULL,
  `verification_token` varchar(255) NOT NULL,
  `user_id` bigint(20) unsigned NOT NULL,
  `student_name` varchar(255) NOT NULL,
  `learning_path` varchar(255) NOT NULL,
  `path_title` varchar(255) NOT NULL,
  `issued_at` timestamp NOT NULL,
  `status` varchar(255) NOT NULL DEFAULT 'active',
  `revoked_reason` text DEFAULT NULL,
  `revoked_at` timestamp NULL DEFAULT NULL,
  `metadata` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_bin DEFAULT NULL CHECK (json_valid(`metadata`)),
  `created_at` timestamp NULL DEFAULT NULL,
  `updated_at` timestamp NULL DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `certificates_user_id_learning_path_unique` (`user_id`,`learning_path`),
  UNIQUE KEY `certificates_certificate_id_unique` (`certificate_id`),
  UNIQUE KEY `certificates_verification_token_unique` (`verification_token`),
  CONSTRAINT `certificates_user_id_foreign` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB AUTO_INCREMENT=37 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `certificates`
--

LOCK TABLES `certificates` WRITE;
/*!40000 ALTER TABLE `certificates` DISABLE KEYS */;
INSERT INTO `certificates` VALUES
(36,'DEMO-CK-KID-2026-5RGV8F','3fdec906-a35b-4802-bcf5-17e1bf9b1be4',26,'Demo Student','kid','Kid Track: Foundations of Computer Science & Visual Coding [DEMO PRESENTATION]','2026-12-02 18:58:22','active',NULL,NULL,'{\"xp\":110,\"completed_levels\":11,\"total_levels\":12,\"achievements_count\":1,\"is_demo\":true,\"demo_notice\":\"GRADUATION PRESENTATION DEMO \\u2014 Official Academic Demonstration Only\"}','2026-12-02 18:58:22','2026-12-02 18:58:22');
/*!40000 ALTER TABLE `certificates` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `challenge_attempts`
--

DROP TABLE IF EXISTS `challenge_attempts`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `challenge_attempts` (
  `id` bigint(20) unsigned NOT NULL AUTO_INCREMENT,
  `user_id` bigint(20) unsigned NOT NULL,
  `challenge_id` bigint(20) unsigned NOT NULL,
  `submitted_solution` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_bin DEFAULT NULL CHECK (json_valid(`submitted_solution`)),
  `blocks_used` int(11) NOT NULL DEFAULT 0,
  `execution_steps` int(11) NOT NULL DEFAULT 0,
  `success` tinyint(1) NOT NULL DEFAULT 0,
  `score` int(11) NOT NULL DEFAULT 0,
  `execution_result` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_bin DEFAULT NULL CHECK (json_valid(`execution_result`)),
  `created_at` timestamp NULL DEFAULT NULL,
  `updated_at` timestamp NULL DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `challenge_attempts_user_id_foreign` (`user_id`),
  KEY `challenge_attempts_challenge_id_foreign` (`challenge_id`),
  CONSTRAINT `challenge_attempts_challenge_id_foreign` FOREIGN KEY (`challenge_id`) REFERENCES `challenges` (`id`) ON DELETE CASCADE,
  CONSTRAINT `challenge_attempts_user_id_foreign` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `challenge_attempts`
--

LOCK TABLES `challenge_attempts` WRITE;
/*!40000 ALTER TABLE `challenge_attempts` DISABLE KEYS */;
/*!40000 ALTER TABLE `challenge_attempts` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `challenges`
--

DROP TABLE IF EXISTS `challenges`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `challenges` (
  `id` bigint(20) unsigned NOT NULL AUTO_INCREMENT,
  `level_id` bigint(20) unsigned NOT NULL,
  `lesson_id` bigint(20) unsigned DEFAULT NULL,
  `title` varchar(255) NOT NULL,
  `description` text DEFAULT NULL,
  `difficulty` varchar(255) NOT NULL DEFAULT 'easy',
  `initial_world` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_bin DEFAULT NULL CHECK (json_valid(`initial_world`)),
  `goal` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_bin DEFAULT NULL CHECK (json_valid(`goal`)),
  `allowed_blocks` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_bin DEFAULT NULL CHECK (json_valid(`allowed_blocks`)),
  `max_blocks` int(11) DEFAULT NULL,
  `hints` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_bin DEFAULT NULL CHECK (json_valid(`hints`)),
  `optimal_blocks` int(11) DEFAULT NULL,
  `max_steps` int(11) DEFAULT NULL,
  `created_at` timestamp NULL DEFAULT NULL,
  `updated_at` timestamp NULL DEFAULT NULL,
  `type` varchar(255) NOT NULL DEFAULT 'code_lab_mission',
  PRIMARY KEY (`id`),
  KEY `challenges_level_id_foreign` (`level_id`),
  KEY `challenges_lesson_id_foreign` (`lesson_id`),
  CONSTRAINT `challenges_lesson_id_foreign` FOREIGN KEY (`lesson_id`) REFERENCES `lessons` (`id`) ON DELETE CASCADE,
  CONSTRAINT `challenges_level_id_foreign` FOREIGN KEY (`level_id`) REFERENCES `levels` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB AUTO_INCREMENT=13 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `challenges`
--

LOCK TABLES `challenges` WRITE;
/*!40000 ALTER TABLE `challenges` DISABLE KEYS */;
INSERT INTO `challenges` VALUES
(1,1,NULL,'Mission 1: First Commands','Guide Robo 3 tiles forward to reach the destination flag.','easy','{\"x\":0,\"y\":0,\"dir\":\"EAST\"}','{\"x\":3,\"y\":0}','[\"MOVE\",\"TURN_RIGHT\",\"TURN_LEFT\"]',5,NULL,NULL,NULL,'2026-10-11 12:47:09','2026-10-11 12:47:09','code_lab_mission'),
(2,2,NULL,'Mission 2: Zigzag Trail','Turn corners carefully to navigate through the winding corridor.','easy','{\"x\":0,\"y\":0,\"dir\":\"EAST\"}','{\"x\":2,\"y\":2}','[\"MOVE\",\"TURN_RIGHT\",\"TURN_LEFT\"]',6,NULL,NULL,NULL,'2026-10-11 12:47:09','2026-10-11 12:47:09','code_lab_mission'),
(3,3,NULL,'Mission 3: Star Patrol','Navigate around the perimeter and land directly on the energy checkpoint.','easy','{\"x\":0,\"y\":0,\"dir\":\"EAST\"}','{\"x\":4,\"y\":1}','[\"MOVE\",\"TURN_RIGHT\",\"TURN_LEFT\"]',7,NULL,NULL,NULL,'2026-10-11 12:47:09','2026-10-11 12:47:09','code_lab_mission'),
(4,4,NULL,'Mission 4: Avoid the Spikes','Plan an alternate route around hazardous tiles to reach safety.','easy','{\"x\":0,\"y\":0,\"dir\":\"EAST\"}','{\"x\":3,\"y\":3}','[\"MOVE\",\"TURN_RIGHT\",\"TURN_LEFT\"]',8,NULL,NULL,NULL,'2026-10-11 12:47:09','2026-10-11 12:47:09','code_lab_mission'),
(5,5,NULL,'Mission 5: Repeat Runner','Traverse a long 6-step stretch using a repeat loop with minimal blocks.','medium','{\"x\":0,\"y\":0,\"dir\":\"EAST\"}','{\"x\":6,\"y\":0}','[\"MOVE\",\"REPEAT\",\"TURN_RIGHT\"]',4,NULL,NULL,NULL,'2026-10-11 12:47:09','2026-10-11 12:47:09','code_lab_mission'),
(6,6,NULL,'Mission 6: Square Patrol','Use nested commands to patrol the courtyard and reach the exit portal.','medium','{\"x\":0,\"y\":0,\"dir\":\"EAST\"}','{\"x\":4,\"y\":4}','[\"MOVE\",\"REPEAT\",\"TURN_RIGHT\",\"TURN_LEFT\"]',6,NULL,NULL,NULL,'2026-10-11 12:47:09','2026-10-11 12:47:09','code_lab_mission'),
(7,13,NULL,'Mission 7: Algorithmic Sprint','Program an efficient coordinate path across the grid.','medium','{\"x\":0,\"y\":0,\"dir\":\"EAST\"}','{\"x\":5,\"y\":2}','[\"MOVE\",\"TURN_RIGHT\",\"TURN_LEFT\",\"REPEAT\"]',7,NULL,NULL,NULL,'2026-10-11 12:47:09','2026-10-11 12:47:09','code_lab_mission'),
(8,15,NULL,'Mission 8: Variable Cache','Calculate your movements strategically to conserve energy and reach the core.','medium','{\"x\":0,\"y\":0,\"dir\":\"EAST\"}','{\"x\":4,\"y\":3}','[\"MOVE\",\"TURN_RIGHT\",\"TURN_LEFT\",\"REPEAT\",\"SET_VAR\"]',6,NULL,NULL,NULL,'2026-10-11 12:47:09','2026-10-11 12:47:09','code_lab_mission'),
(9,18,NULL,'Mission 9: Conditional Bypass','Use conditional IF logic to check obstacles before advancing.','hard','{\"x\":0,\"y\":0,\"dir\":\"EAST\"}','{\"x\":5,\"y\":4}','[\"MOVE\",\"TURN_RIGHT\",\"TURN_LEFT\",\"IF\",\"REPEAT\"]',8,NULL,NULL,NULL,'2026-10-11 12:47:09','2026-10-11 12:47:09','code_lab_mission'),
(10,20,NULL,'Mission 10: Loop Optimization','Traverse a complex distance using strict block limits and advanced looping.','hard','{\"x\":0,\"y\":0,\"dir\":\"EAST\"}','{\"x\":7,\"y\":2}','[\"MOVE\",\"TURN_RIGHT\",\"TURN_LEFT\",\"REPEAT\"]',5,NULL,NULL,NULL,'2026-10-11 12:47:09','2026-10-11 12:47:09','code_lab_mission'),
(11,22,NULL,'Mission 11: Nested Labyrinth','Master a multi-tiered obstacle grid combining loops and conditional turns.','hard','{\"x\":0,\"y\":0,\"dir\":\"EAST\"}','{\"x\":6,\"y\":5}','[\"MOVE\",\"TURN_RIGHT\",\"TURN_LEFT\",\"IF\",\"REPEAT\"]',10,NULL,NULL,NULL,'2026-10-11 12:47:09','2026-10-11 12:47:09','code_lab_mission'),
(12,26,NULL,'Mission 12: Master Algorithm Challenge','The ultimate logic test: navigate dynamic hazards with an optimized algorithm.','hard','{\"x\":0,\"y\":0,\"dir\":\"EAST\"}','{\"x\":7,\"y\":5}','[\"MOVE\",\"TURN_RIGHT\",\"TURN_LEFT\",\"IF\",\"REPEAT\"]',9,NULL,NULL,NULL,'2026-10-11 12:47:09','2026-10-11 12:47:09','code_lab_mission');
/*!40000 ALTER TABLE `challenges` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `child_profiles`
--

DROP TABLE IF EXISTS `child_profiles`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `child_profiles` (
  `id` bigint(20) unsigned NOT NULL AUTO_INCREMENT,
  `user_id` bigint(20) unsigned NOT NULL,
  `avatar` varchar(255) DEFAULT NULL,
  `age` int(11) DEFAULT NULL,
  `created_at` timestamp NULL DEFAULT NULL,
  `updated_at` timestamp NULL DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `child_profiles_user_id_foreign` (`user_id`),
  CONSTRAINT `child_profiles_user_id_foreign` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB AUTO_INCREMENT=24 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `child_profiles`
--

LOCK TABLES `child_profiles` WRITE;
/*!40000 ALTER TABLE `child_profiles` DISABLE KEYS */;
INSERT INTO `child_profiles` VALUES
(1,3,'default.png',8,'2026-10-11 12:47:08','2026-10-11 12:47:08'),
(2,4,'default.png',NULL,'2026-09-10 08:29:26','2026-09-10 08:29:26'),
(3,5,'default.png',8,'2026-10-11 12:47:08','2026-10-11 12:47:08'),
(4,6,'default.png',12,'2026-10-11 12:47:08','2026-10-11 12:47:08'),
(5,7,'default.png',12,'2026-10-11 12:47:09','2026-10-11 12:47:09'),
(12,15,'avatar_leo.png',8,'2026-10-11 12:47:06','2026-10-11 12:47:06'),
(13,16,'avatar_maya.png',9,'2026-10-11 12:47:06','2026-10-11 12:47:06'),
(14,17,'avatar_yasmine.png',7,'2026-10-11 12:47:06','2026-10-11 12:47:06'),
(15,18,'avatar_adam.png',10,'2026-10-11 12:47:07','2026-10-11 12:47:07'),
(16,19,'avatar_zack.png',12,'2026-10-11 12:47:07','2026-10-11 12:47:07'),
(17,20,'avatar_layla.png',13,'2026-10-11 12:47:07','2026-10-11 12:47:07'),
(18,21,'avatar_marcus.png',11,'2026-10-11 12:47:08','2026-10-11 12:47:08'),
(19,22,'avatar_amina.png',14,'2026-10-11 12:47:08','2026-10-11 12:47:08'),
(20,23,'avatar_david.png',13,'2026-10-11 12:47:08','2026-10-11 12:47:08'),
(21,25,'default.png',NULL,'2026-10-22 12:42:22','2026-10-22 12:42:22'),
(22,26,'ninja.png',8,NULL,'2026-12-02 18:58:20'),
(23,27,'default.png',NULL,'2026-11-01 10:20:08','2026-11-01 10:20:08');
/*!40000 ALTER TABLE `child_profiles` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `code_game_progress`
--

DROP TABLE IF EXISTS `code_game_progress`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `code_game_progress` (
  `id` bigint(20) unsigned NOT NULL AUTO_INCREMENT,
  `user_id` bigint(20) unsigned NOT NULL,
  `game_key` varchar(255) NOT NULL,
  `level_id` int(11) NOT NULL,
  `completed` tinyint(1) NOT NULL DEFAULT 0,
  `best_command_count` int(11) DEFAULT NULL,
  `completed_at` timestamp NULL DEFAULT NULL,
  `created_at` timestamp NULL DEFAULT NULL,
  `updated_at` timestamp NULL DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `code_game_progress_user_id_game_key_level_id_unique` (`user_id`,`game_key`,`level_id`),
  CONSTRAINT `code_game_progress_user_id_foreign` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB AUTO_INCREMENT=5 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `code_game_progress`
--

LOCK TABLES `code_game_progress` WRITE;
/*!40000 ALTER TABLE `code_game_progress` DISABLE KEYS */;
INSERT INTO `code_game_progress` VALUES
(1,5,'cube-counter',1,1,1,'2026-09-12 15:00:11','2026-09-11 15:36:14','2026-09-11 15:36:14'),
(2,5,'cube-counter',2,1,3,'2026-09-11 15:36:45','2026-09-11 15:36:45','2026-09-11 15:36:45'),
(3,5,'cube-counter',3,1,2,'2026-09-11 15:38:18','2026-09-11 15:38:18','2026-09-11 15:38:18'),
(4,5,'cube-counter',4,1,3,'2026-09-11 15:39:33','2026-09-11 15:39:33','2026-09-11 15:39:33');
/*!40000 ALTER TABLE `code_game_progress` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `failed_jobs`
--

DROP TABLE IF EXISTS `failed_jobs`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `failed_jobs` (
  `id` bigint(20) unsigned NOT NULL AUTO_INCREMENT,
  `uuid` varchar(255) NOT NULL,
  `connection` text NOT NULL,
  `queue` text NOT NULL,
  `payload` longtext NOT NULL,
  `exception` longtext NOT NULL,
  `failed_at` timestamp NOT NULL DEFAULT current_timestamp(),
  PRIMARY KEY (`id`),
  UNIQUE KEY `failed_jobs_uuid_unique` (`uuid`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `failed_jobs`
--

LOCK TABLES `failed_jobs` WRITE;
/*!40000 ALTER TABLE `failed_jobs` DISABLE KEYS */;
/*!40000 ALTER TABLE `failed_jobs` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `job_batches`
--

DROP TABLE IF EXISTS `job_batches`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `job_batches` (
  `id` varchar(255) NOT NULL,
  `name` varchar(255) NOT NULL,
  `total_jobs` int(11) NOT NULL,
  `pending_jobs` int(11) NOT NULL,
  `failed_jobs` int(11) NOT NULL,
  `failed_job_ids` longtext NOT NULL,
  `options` mediumtext DEFAULT NULL,
  `cancelled_at` int(11) DEFAULT NULL,
  `created_at` int(11) NOT NULL,
  `finished_at` int(11) DEFAULT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `job_batches`
--

LOCK TABLES `job_batches` WRITE;
/*!40000 ALTER TABLE `job_batches` DISABLE KEYS */;
/*!40000 ALTER TABLE `job_batches` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `jobs`
--

DROP TABLE IF EXISTS `jobs`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `jobs` (
  `id` bigint(20) unsigned NOT NULL AUTO_INCREMENT,
  `queue` varchar(255) NOT NULL,
  `payload` longtext NOT NULL,
  `attempts` tinyint(3) unsigned NOT NULL,
  `reserved_at` int(10) unsigned DEFAULT NULL,
  `available_at` int(10) unsigned NOT NULL,
  `created_at` int(10) unsigned NOT NULL,
  PRIMARY KEY (`id`),
  KEY `jobs_queue_index` (`queue`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `jobs`
--

LOCK TABLES `jobs` WRITE;
/*!40000 ALTER TABLE `jobs` DISABLE KEYS */;
/*!40000 ALTER TABLE `jobs` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `lessons`
--

DROP TABLE IF EXISTS `lessons`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `lessons` (
  `id` bigint(20) unsigned NOT NULL AUTO_INCREMENT,
  `level_id` bigint(20) unsigned NOT NULL,
  `title` varchar(255) NOT NULL,
  `description` text DEFAULT NULL,
  `content` longtext DEFAULT NULL,
  `order` int(11) NOT NULL DEFAULT 0,
  `estimated_duration` int(11) NOT NULL DEFAULT 5 COMMENT 'in minutes',
  `created_at` timestamp NULL DEFAULT NULL,
  `updated_at` timestamp NULL DEFAULT NULL,
  `age_group` varchar(20) DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `lessons_level_id_foreign` (`level_id`),
  CONSTRAINT `lessons_level_id_foreign` FOREIGN KEY (`level_id`) REFERENCES `levels` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB AUTO_INCREMENT=29 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `lessons`
--

LOCK TABLES `lessons` WRITE;
/*!40000 ALTER TABLE `lessons` DISABLE KEYS */;
INSERT INTO `lessons` VALUES
(1,1,'What Is Coding?','Learn what a program is and how computers follow instructions.','[{\"type\":\"text\",\"badge\":\"LEARN\",\"title\":\"What is a Program?\",\"body\":\"A <strong>program<\\/strong> is a list of instructions that tells the computer what to do.<br><br>Computers are super fast, but they cannot think for themselves. They need <em>you<\\/em> to give them clear instructions!\"},{\"type\":\"interactive\",\"interactiveType\":\"see\",\"badge\":\"SEE\",\"title\":\"Watch Robo Follow Instructions\",\"body\":\"See how two MOVE commands guide Robo straight to the flag!\",\"commands\":[{\"type\":\"MOVE\"},{\"type\":\"MOVE\"}],\"world\":{\"width\":3,\"height\":1,\"playerStart\":{\"x\":0,\"y\":0},\"playerStartDirection\":\"EAST\",\"target\":{\"x\":2,\"y\":0},\"obstacles\":[]}},{\"type\":\"interactive\",\"interactiveType\":\"think\",\"badge\":\"THINK\",\"question\":\"Does a computer know what to do without instructions?\",\"options\":[\"Yes, computers guess on their own.\",\"No, they need instructions from us.\"],\"correct\":1},{\"type\":\"interactive\",\"interactiveType\":\"try\",\"badge\":\"TRY\",\"title\":\"Your Turn: Guide Robo!\",\"goal\":\"Add a MOVE block to help Robo reach the flag.\",\"allowedBlocks\":[\"codekid_move\"],\"world\":{\"width\":3,\"height\":1,\"playerStart\":{\"x\":0,\"y\":0},\"playerStartDirection\":\"EAST\",\"target\":{\"x\":2,\"y\":0},\"obstacles\":[]}}]',1,5,'2026-10-11 09:44:20','2026-10-11 09:44:20','kid'),
(2,2,'Give Me Commands','Order matters when giving instructions.','[{\"type\":\"text\",\"badge\":\"LEARN\",\"title\":\"Sequence Means Order\",\"body\":\"When we code, <strong>order matters<\\/strong>!<br><br>Think about putting on your shoes and socks. If you put your shoes on first, you cannot put your socks on! Code works the exact same way.\"},{\"type\":\"interactive\",\"interactiveType\":\"see\",\"badge\":\"SEE\",\"title\":\"Watch the Sequence\",\"body\":\"Robo moves forward, then turns right!\",\"commands\":[{\"type\":\"MOVE\"},{\"type\":\"TURN_RIGHT\"}],\"world\":{\"width\":3,\"height\":3,\"playerStart\":{\"x\":0,\"y\":0},\"playerStartDirection\":\"EAST\",\"target\":{\"x\":-1,\"y\":-1},\"obstacles\":[]}},{\"type\":\"interactive\",\"interactiveType\":\"think\",\"badge\":\"THINK\",\"question\":\"If you want to walk through a closed door, what is the right order?\",\"options\":[\"Walk forward, then open the door.\",\"Open the door, then walk forward.\"],\"correct\":1},{\"type\":\"interactive\",\"interactiveType\":\"try\",\"badge\":\"TRY\",\"title\":\"Two Steps in Order\",\"goal\":\"Place two MOVE blocks in order to reach the flag.\",\"allowedBlocks\":[\"codekid_move\"],\"world\":{\"width\":3,\"height\":1,\"playerStart\":{\"x\":0,\"y\":0},\"playerStartDirection\":\"EAST\",\"target\":{\"x\":2,\"y\":0},\"obstacles\":[]}}]',1,5,'2026-10-11 09:44:20','2026-10-11 09:44:20','kid'),
(3,3,'Move & Turn','Control Robo\'s direction with movement and turning.','[{\"type\":\"text\",\"badge\":\"LEARN\",\"title\":\"Turning Corners\",\"body\":\"Robo can do more than walk straight! With <strong>TURN RIGHT<\\/strong> and <strong>TURN LEFT<\\/strong>, you can guide Robo around corners and through any maze.\"},{\"type\":\"interactive\",\"interactiveType\":\"see\",\"badge\":\"SEE\",\"title\":\"Watch Robo Turn\",\"body\":\"Watch Robo move, turn right, and move down to the flag!\",\"commands\":[{\"type\":\"MOVE\"},{\"type\":\"TURN_RIGHT\"},{\"type\":\"MOVE\"}],\"world\":{\"width\":3,\"height\":3,\"playerStart\":{\"x\":0,\"y\":0},\"playerStartDirection\":\"EAST\",\"target\":{\"x\":1,\"y\":1},\"obstacles\":[]}},{\"type\":\"interactive\",\"interactiveType\":\"think\",\"badge\":\"THINK\",\"question\":\"If Robo is facing East (right) and turns right, which way is Robo facing?\",\"options\":[\"North (Up)\",\"South (Down)\",\"West (Left)\"],\"correct\":1},{\"type\":\"interactive\",\"interactiveType\":\"try\",\"badge\":\"TRY\",\"title\":\"Navigate the Corner\",\"goal\":\"Move, turn right, and move to reach the flag!\",\"allowedBlocks\":[\"codekid_move\",\"codekid_turn\"],\"world\":{\"width\":3,\"height\":3,\"playerStart\":{\"x\":0,\"y\":0},\"playerStartDirection\":\"EAST\",\"target\":{\"x\":1,\"y\":1},\"obstacles\":[]}}]',1,8,'2026-10-11 09:44:20','2026-10-11 09:44:20','kid'),
(4,4,'Repeat It','Why repeat yourself when a loop can do it?','[{\"type\":\"text\",\"badge\":\"LEARN\",\"title\":\"Why Repeat?\",\"body\":\"Imagine writing: MOVE, MOVE, MOVE, MOVE... That is exhausting!<br><br>Smart programmers use a <strong>REPEAT<\\/strong> block to tell the computer: \'Do this 4 times!\'\"},{\"type\":\"interactive\",\"interactiveType\":\"see\",\"badge\":\"SEE\",\"title\":\"Watch the Repeat Block\",\"body\":\"See how a single REPEAT 3 block moves Robo 3 spaces!\",\"commands\":[{\"type\":\"REPEAT\",\"times\":3,\"body\":[{\"type\":\"MOVE\"}]}],\"world\":{\"width\":4,\"height\":1,\"playerStart\":{\"x\":0,\"y\":0},\"playerStartDirection\":\"EAST\",\"target\":{\"x\":3,\"y\":0},\"obstacles\":[]}},{\"type\":\"interactive\",\"interactiveType\":\"think\",\"badge\":\"THINK\",\"question\":\"What is the best way to move forward 4 times?\",\"options\":[\"Drag 4 separate MOVE blocks.\",\"Use 1 REPEAT block set to 4.\"],\"correct\":1},{\"type\":\"interactive\",\"interactiveType\":\"try\",\"badge\":\"TRY\",\"title\":\"Use Repeat\",\"goal\":\"Use a REPEAT loop to reach the target flag in fewer blocks!\",\"allowedBlocks\":[\"codekid_move\",\"codekid_repeat\"],\"world\":{\"width\":4,\"height\":1,\"playerStart\":{\"x\":0,\"y\":0},\"playerStartDirection\":\"EAST\",\"target\":{\"x\":3,\"y\":0},\"obstacles\":[]}}]',1,5,'2026-10-11 09:44:20','2026-10-11 09:44:20','kid'),
(5,5,'Loops','Mastering loops for longer journeys.','[{\"type\":\"text\",\"badge\":\"LEARN\",\"title\":\"Inside the Loop\",\"body\":\"Any command you put <em>inside<\\/em> the loop block gets repeated.<br><br>Loops are one of the most powerful super-powers in programming!\"},{\"type\":\"interactive\",\"interactiveType\":\"see\",\"badge\":\"SEE\",\"title\":\"A 4-Step Loop\",\"body\":\"Watch Robo walk 4 steps using one loop!\",\"commands\":[{\"type\":\"REPEAT\",\"times\":4,\"body\":[{\"type\":\"MOVE\"}]}],\"world\":{\"width\":5,\"height\":1,\"playerStart\":{\"x\":0,\"y\":0},\"playerStartDirection\":\"EAST\",\"target\":{\"x\":4,\"y\":0},\"obstacles\":[]}},{\"type\":\"interactive\",\"interactiveType\":\"think\",\"badge\":\"THINK\",\"question\":\"If a loop repeats 4 times, and has 1 MOVE inside, how many steps does Robo take?\",\"options\":[\"1 step\",\"4 steps\",\"5 steps\"],\"correct\":1},{\"type\":\"interactive\",\"interactiveType\":\"try\",\"badge\":\"TRY\",\"title\":\"Cross the Long Path\",\"goal\":\"Set the loop to repeat 4 times and reach the flag!\",\"allowedBlocks\":[\"codekid_move\",\"codekid_repeat\"],\"world\":{\"width\":5,\"height\":1,\"playerStart\":{\"x\":0,\"y\":0},\"playerStartDirection\":\"EAST\",\"target\":{\"x\":4,\"y\":0},\"obstacles\":[]}}]',1,8,'2026-10-11 09:44:20','2026-10-11 09:44:20','kid'),
(6,6,'Make a Choice','Help Robo make decisions using IF.','[{\"type\":\"text\",\"badge\":\"LEARN\",\"title\":\"What is an IF Condition?\",\"body\":\"Sometimes we only want to do something <strong>IF<\\/strong> something else is true!<br><br>Example: <em>\'IF it is raining, take an umbrella!\'<\\/em><br>If it is sunny, you don\'t need the umbrella.\"},{\"type\":\"interactive\",\"interactiveType\":\"see\",\"badge\":\"SEE\",\"title\":\"Check Before Moving\",\"body\":\"Robo checks if the path is clear before taking a step!\",\"commands\":[{\"type\":\"IF_CLEAR\",\"body\":[{\"type\":\"MOVE\"}]}],\"world\":{\"width\":3,\"height\":1,\"playerStart\":{\"x\":0,\"y\":0},\"playerStartDirection\":\"EAST\",\"target\":{\"x\":1,\"y\":0},\"obstacles\":[{\"x\":2,\"y\":0}]}},{\"type\":\"interactive\",\"interactiveType\":\"think\",\"badge\":\"THINK\",\"question\":\"What does an IF block do?\",\"options\":[\"Makes a decision based on a condition.\",\"Repeats forever without stopping.\"],\"correct\":0},{\"type\":\"interactive\",\"interactiveType\":\"try\",\"badge\":\"TRY\",\"title\":\"Use an IF Block\",\"goal\":\"Use \'If path is clear\' to reach the flag safely without bumping into the obstacle.\",\"allowedBlocks\":[\"codekid_move\",\"codekid_if\"],\"world\":{\"width\":3,\"height\":1,\"playerStart\":{\"x\":0,\"y\":0},\"playerStartDirection\":\"EAST\",\"target\":{\"x\":1,\"y\":0},\"obstacles\":[{\"x\":2,\"y\":0}]}}]',1,8,'2026-10-11 09:44:20','2026-10-11 09:44:20','kid'),
(7,7,'True or False','Understanding yes or no, true or false.','[{\"type\":\"text\",\"badge\":\"LEARN\",\"title\":\"True or False?\",\"body\":\"Computers test conditions to see if they are <strong>TRUE<\\/strong> or <strong>FALSE<\\/strong>.<br><br>Is the door open? TRUE or FALSE.<br>Is there a wall ahead? TRUE or FALSE.\"},{\"type\":\"interactive\",\"interactiveType\":\"see\",\"badge\":\"SEE\",\"title\":\"Testing Conditions\",\"body\":\"Watch Robo test if the path is clear!\",\"commands\":[{\"type\":\"MOVE\"}],\"world\":{\"width\":3,\"height\":1,\"playerStart\":{\"x\":0,\"y\":0},\"playerStartDirection\":\"EAST\",\"target\":{\"x\":1,\"y\":0},\"obstacles\":[]}},{\"type\":\"interactive\",\"interactiveType\":\"think\",\"badge\":\"THINK\",\"question\":\"If a brick wall is right in front of Robo, is the path clear?\",\"options\":[\"TRUE\",\"FALSE\"],\"correct\":1},{\"type\":\"interactive\",\"interactiveType\":\"try\",\"badge\":\"TRY\",\"title\":\"Step Safely\",\"goal\":\"Move Robo forward to the goal flag.\",\"allowedBlocks\":[\"codekid_move\",\"codekid_if\"],\"world\":{\"width\":3,\"height\":1,\"playerStart\":{\"x\":0,\"y\":0},\"playerStartDirection\":\"EAST\",\"target\":{\"x\":1,\"y\":0},\"obstacles\":[]}}]',1,5,'2026-10-11 09:44:20','2026-10-11 09:44:20','kid'),
(8,8,'Remember Things','Meet variables — memory boxes for your program.','[{\"type\":\"text\",\"badge\":\"LEARN\",\"title\":\"Memory Boxes (Variables)\",\"body\":\"A <strong>variable<\\/strong> is like a labeled box where your program saves information.<br><br>You can have a box named <code>score<\\/code> or <code>coins<\\/code> to remember numbers while your game plays!\"},{\"type\":\"interactive\",\"interactiveType\":\"see\",\"badge\":\"SEE\",\"title\":\"Watch the Variable\",\"body\":\"See the variable \'score\' start at 1, then change to 2, then 3!\",\"commands\":[{\"type\":\"SET_VARIABLE\",\"variable\":\"score\",\"value\":1},{\"type\":\"SET_VARIABLE\",\"variable\":\"score\",\"value\":2},{\"type\":\"SET_VARIABLE\",\"variable\":\"score\",\"value\":3}],\"world\":{\"width\":1,\"height\":1,\"playerStart\":{\"x\":0,\"y\":0},\"playerStartDirection\":\"EAST\",\"target\":{\"x\":-1,\"y\":-1},\"obstacles\":[]}},{\"type\":\"interactive\",\"interactiveType\":\"think\",\"badge\":\"THINK\",\"question\":\"What is a variable used for in coding?\",\"options\":[\"To remember information in a named box.\",\"To turn off the computer.\"],\"correct\":0},{\"type\":\"interactive\",\"interactiveType\":\"try\",\"badge\":\"TRY\",\"title\":\"Walk to the Goal\",\"goal\":\"Help Robo reach the flag to complete the memory lesson!\",\"allowedBlocks\":[\"codekid_move\"],\"world\":{\"width\":3,\"height\":1,\"playerStart\":{\"x\":0,\"y\":0},\"playerStartDirection\":\"EAST\",\"target\":{\"x\":2,\"y\":0},\"obstacles\":[]}}]',1,5,'2026-10-11 09:44:20','2026-10-11 09:44:20','kid'),
(9,9,'Score & Counters','Changing variable values during the game.','[{\"type\":\"text\",\"badge\":\"LEARN\",\"title\":\"Updating Variables\",\"body\":\"We can change the value inside our memory box!<br><br>Every time Robo grabs a star, we do:<br><code>score = score + 1<\\/code><br>That increases the score by 1!\"},{\"type\":\"interactive\",\"interactiveType\":\"see\",\"badge\":\"SEE\",\"title\":\"Counting Points\",\"body\":\"Watch the score variable go from 10 to 20!\",\"commands\":[{\"type\":\"SET_VARIABLE\",\"variable\":\"score\",\"value\":10},{\"type\":\"SET_VARIABLE\",\"variable\":\"score\",\"value\":20}],\"world\":{\"width\":1,\"height\":1,\"playerStart\":{\"x\":0,\"y\":0},\"playerStartDirection\":\"EAST\",\"target\":{\"x\":-1,\"y\":-1},\"obstacles\":[]}},{\"type\":\"interactive\",\"interactiveType\":\"think\",\"badge\":\"THINK\",\"question\":\"If your score is 2, and you add 1 more point, what is the new score?\",\"options\":[\"1\",\"3\",\"4\"],\"correct\":1},{\"type\":\"interactive\",\"interactiveType\":\"try\",\"badge\":\"TRY\",\"title\":\"Collect the Score\",\"goal\":\"Use a repeat loop to guide Robo 3 steps to the score flag!\",\"allowedBlocks\":[\"codekid_move\",\"codekid_repeat\"],\"world\":{\"width\":4,\"height\":1,\"playerStart\":{\"x\":0,\"y\":0},\"playerStartDirection\":\"EAST\",\"target\":{\"x\":3,\"y\":0},\"obstacles\":[]}}]',1,8,'2026-10-11 09:44:20','2026-10-11 09:44:20','kid'),
(10,10,'Find the Bug','Be a code detective and fix broken instructions.','[{\"type\":\"text\",\"badge\":\"LEARN\",\"title\":\"What is a Bug?\",\"body\":\"A <strong>bug<\\/strong> is a mistake in a computer program that makes it do the wrong thing.<br><br><strong>Debugging<\\/strong> means finding the mistake and fixing it! Every great programmer is a skilled bug detective.\"},{\"type\":\"interactive\",\"interactiveType\":\"see\",\"badge\":\"SEE\",\"title\":\"Watch the Fix\",\"body\":\"See how fixing the turn direction lets Robo reach the flag!\",\"commands\":[{\"type\":\"MOVE\"},{\"type\":\"TURN_RIGHT\"},{\"type\":\"MOVE\"}],\"world\":{\"width\":3,\"height\":3,\"playerStart\":{\"x\":0,\"y\":0},\"playerStartDirection\":\"EAST\",\"target\":{\"x\":1,\"y\":1},\"obstacles\":[]}},{\"type\":\"interactive\",\"interactiveType\":\"think\",\"badge\":\"THINK\",\"question\":\"What is debugging?\",\"options\":[\"Catching real bugs in the garden.\",\"Finding and fixing mistakes in code.\"],\"correct\":1},{\"type\":\"interactive\",\"interactiveType\":\"try\",\"badge\":\"TRY\",\"title\":\"Fix the Wrong Turn!\",\"goal\":\"The code turns the wrong way (LEFT instead of RIGHT). Fix it to reach the flag!\",\"allowedBlocks\":[\"codekid_move\",\"codekid_turn\"],\"initialBlocks\":\"<xml><block type=\\\"codekid_move\\\"><next><block type=\\\"codekid_turn\\\"><field name=\\\"DIRECTION\\\">LEFT<\\/field><next><block type=\\\"codekid_move\\\"><\\/block><\\/next><\\/block><\\/next><\\/block><\\/xml>\",\"world\":{\"width\":3,\"height\":3,\"playerStart\":{\"x\":0,\"y\":0},\"playerStartDirection\":\"EAST\",\"target\":{\"x\":1,\"y\":1},\"obstacles\":[]}}]',1,10,'2026-10-11 09:44:20','2026-10-11 09:44:20','kid'),
(11,11,'Build an Algorithm','Thinking in step-by-step recipes to solve big problems.','[{\"type\":\"text\",\"badge\":\"LEARN\",\"title\":\"What is an Algorithm?\",\"body\":\"An <strong>algorithm<\\/strong> is a step-by-step recipe to solve a puzzle.<br><br>Before you drag blocks, look at the maze and think: What steps do I need? Break it into small pieces!\"},{\"type\":\"interactive\",\"interactiveType\":\"see\",\"badge\":\"SEE\",\"title\":\"A 2-Part Algorithm\",\"body\":\"Watch Robo move forward, turn right, and step forward to the goal!\",\"commands\":[{\"type\":\"MOVE\"},{\"type\":\"MOVE\"},{\"type\":\"TURN_RIGHT\"},{\"type\":\"MOVE\"}],\"world\":{\"width\":3,\"height\":3,\"playerStart\":{\"x\":0,\"y\":0},\"playerStartDirection\":\"EAST\",\"target\":{\"x\":2,\"y\":1},\"obstacles\":[]}},{\"type\":\"interactive\",\"interactiveType\":\"think\",\"badge\":\"THINK\",\"question\":\"What should you do before writing code?\",\"options\":[\"Break the problem into clear steps.\",\"Guess randomly without looking.\"],\"correct\":0},{\"type\":\"interactive\",\"interactiveType\":\"try\",\"badge\":\"TRY\",\"title\":\"Build Your Algorithm\",\"goal\":\"Plan your steps to reach the flag around the obstacle!\",\"allowedBlocks\":[\"codekid_move\",\"codekid_turn\"],\"world\":{\"width\":3,\"height\":3,\"playerStart\":{\"x\":0,\"y\":0},\"playerStartDirection\":\"EAST\",\"target\":{\"x\":2,\"y\":1},\"obstacles\":[{\"x\":1,\"y\":0}]}}]',1,8,'2026-10-11 09:44:20','2026-10-11 09:44:20','kid'),
(12,12,'Final Lesson','The grand graduation puzzle combining loops, turns, and sequencing!','[{\"type\":\"text\",\"badge\":\"LEARN\",\"title\":\"Kids Graduation Challenge!\",\"body\":\"You have learned all the core foundations of computer science:<br><br>\\u2714\\ufe0f Commands & Sequence<br>\\u2714\\ufe0f Moving & Turning<br>\\u2714\\ufe0f Repeat Loops<br>\\u2714\\ufe0f IF Conditions<br>\\u2714\\ufe0f Variables<br>\\u2714\\ufe0f Debugging<br><br>Now put it all together for the final mission!\"},{\"type\":\"interactive\",\"interactiveType\":\"see\",\"badge\":\"SEE\",\"title\":\"The Grand Solution\",\"body\":\"Watch Robo navigate the graduation maze!\",\"commands\":[{\"type\":\"REPEAT\",\"times\":3,\"body\":[{\"type\":\"MOVE\"}]},{\"type\":\"TURN_RIGHT\"},{\"type\":\"REPEAT\",\"times\":3,\"body\":[{\"type\":\"MOVE\"}]}],\"world\":{\"width\":4,\"height\":4,\"playerStart\":{\"x\":0,\"y\":0},\"playerStartDirection\":\"EAST\",\"target\":{\"x\":3,\"y\":3},\"obstacles\":[{\"x\":1,\"y\":0},{\"x\":2,\"y\":1}]}},{\"type\":\"interactive\",\"interactiveType\":\"think\",\"badge\":\"THINK\",\"question\":\"Which tool lets us repeat an action multiple times cleanly?\",\"options\":[\"A Loop\",\"A Bug\",\"A Keyboard\"],\"correct\":0},{\"type\":\"interactive\",\"interactiveType\":\"try\",\"badge\":\"TRY\",\"title\":\"Final Maze Challenge\",\"goal\":\"Use loops and turns to guide Robo to the graduation flag!\",\"allowedBlocks\":[\"codekid_move\",\"codekid_turn\",\"codekid_repeat\"],\"world\":{\"width\":4,\"height\":4,\"playerStart\":{\"x\":0,\"y\":0},\"playerStartDirection\":\"EAST\",\"target\":{\"x\":3,\"y\":3},\"obstacles\":[{\"x\":1,\"y\":0},{\"x\":2,\"y\":1},{\"x\":3,\"y\":2}]}}]',1,15,'2026-10-11 09:44:20','2026-10-11 09:44:20','kid'),
(13,13,'How Programs Work','Understand the Input -> Processing -> Output computational pipeline.','[{\"type\":\"text\",\"badge\":\"LEARN\",\"title\":\"The Von Neumann Architecture & IPO\",\"body\":\"Every software system operates on the <strong>IPO Model<\\/strong>:<br><br>1. <strong>Input:<\\/strong> Sensors, mouse clicks, keyboard events.<br>2. <strong>Processing:<\\/strong> The CPU evaluates instructions sequentially in memory.<br>3. <strong>Output:<\\/strong> Pixels rendered to screen, audio, or persistent state.<br><br>Code is the exact mathematical blueprint that directs the processing stage.\"},{\"type\":\"interactive\",\"interactiveType\":\"see\",\"badge\":\"SEE\",\"title\":\"Execution Pipeline in Action\",\"body\":\"Watch the instruction pointer execute commands sequentially to update world state.\",\"commands\":[{\"type\":\"MOVE\"},{\"type\":\"MOVE\"},{\"type\":\"TURN_RIGHT\"}],\"world\":{\"width\":4,\"height\":3,\"playerStart\":{\"x\":0,\"y\":0},\"playerStartDirection\":\"EAST\",\"target\":{\"x\":2,\"y\":0},\"obstacles\":[]}},{\"type\":\"interactive\",\"interactiveType\":\"think\",\"badge\":\"THINK\",\"question\":\"In a video game engine, which component represents the \'Processing\' stage?\",\"options\":[\"Reading joystick input (Input)\",\"Calculating player physics and collisions (Processing)\",\"Displaying frames on the monitor (Output)\"],\"correct\":1},{\"type\":\"interactive\",\"interactiveType\":\"try\",\"badge\":\"TRY\",\"title\":\"Execute the Pipeline\",\"goal\":\"Program a sequential coordinate transition to reach the target flag.\",\"allowedBlocks\":[\"codekid_move\",\"codekid_turn\"],\"world\":{\"width\":4,\"height\":3,\"playerStart\":{\"x\":0,\"y\":0},\"playerStartDirection\":\"EAST\",\"target\":{\"x\":2,\"y\":1},\"obstacles\":[]}}]',1,6,'2026-10-11 09:44:20','2026-10-11 09:44:20','teen'),
(14,14,'Algorithms & Sequences','Formal algorithm specification, deterministic flow, and step efficiency.','[{\"type\":\"text\",\"badge\":\"LEARN\",\"title\":\"What Defines an Algorithm?\",\"body\":\"An <strong>algorithm<\\/strong> is an unambiguous, step-by-step procedure designed to solve a computational problem.<br><br>Key properties of algorithms:<br>\\u2022 <strong>Determinism:<\\/strong> Given the same input, it always produces the same output.<br>\\u2022 <strong>Finiteness:<\\/strong> It must terminate after a finite number of steps.<br>\\u2022 <strong>Correctness:<\\/strong> It guarantees meeting the goal specification.\"},{\"type\":\"interactive\",\"interactiveType\":\"see\",\"badge\":\"SEE\",\"title\":\"Obstacle Avoidance Sequence\",\"body\":\"Observe an algorithm circumventing barrier blocks efficiently.\",\"commands\":[{\"type\":\"MOVE\"},{\"type\":\"TURN_RIGHT\"},{\"type\":\"MOVE\"},{\"type\":\"TURN_LEFT\"},{\"type\":\"MOVE\"}],\"world\":{\"width\":4,\"height\":3,\"playerStart\":{\"x\":0,\"y\":0},\"playerStartDirection\":\"EAST\",\"target\":{\"x\":2,\"y\":1},\"obstacles\":[{\"x\":1,\"y\":0}]}},{\"type\":\"interactive\",\"interactiveType\":\"think\",\"badge\":\"THINK\",\"question\":\"If an algorithm runs indefinitely without ever stopping, which requirement does it violate?\",\"options\":[\"Determinism\",\"Finiteness (Termination)\",\"Efficiency\"],\"correct\":1},{\"type\":\"interactive\",\"interactiveType\":\"try\",\"badge\":\"TRY\",\"title\":\"Pathfinding Sequence\",\"goal\":\"Construct an algorithm to circumvent the obstacle barrier and reach the goal.\",\"allowedBlocks\":[\"codekid_move\",\"codekid_turn\"],\"world\":{\"width\":4,\"height\":3,\"playerStart\":{\"x\":0,\"y\":0},\"playerStartDirection\":\"EAST\",\"target\":{\"x\":2,\"y\":1},\"obstacles\":[{\"x\":1,\"y\":0}]}}]',1,8,'2026-10-11 09:44:20','2026-10-11 09:44:20','teen'),
(15,15,'Variables','Memory allocation, identifiers, and typed values (int, float, bool, string).','[{\"type\":\"text\",\"badge\":\"LEARN\",\"title\":\"Variables and Memory Addresses\",\"body\":\"A <strong>variable<\\/strong> is a symbolic name bound to a specific location in computer memory (RAM).<br><br>In typed languages like C++:<br><code>int score = 0;<\\/code> allocates 4 bytes for an integer.<br><code>bool isAlive = true;<\\/code> allocates 1 byte for a boolean flag.<br><br>The identifier allows you to read and write that memory location anytime.\"},{\"type\":\"interactive\",\"interactiveType\":\"see\",\"badge\":\"SEE\",\"title\":\"Memory State Tracking\",\"body\":\"Watch the variable inspector display memory updates in real time.\",\"commands\":[{\"type\":\"SET_VARIABLE\",\"variable\":\"score\",\"value\":100},{\"type\":\"SET_VARIABLE\",\"variable\":\"lives\",\"value\":3}],\"world\":{\"width\":1,\"height\":1,\"playerStart\":{\"x\":0,\"y\":0},\"playerStartDirection\":\"EAST\",\"target\":{\"x\":-1,\"y\":-1},\"obstacles\":[]}},{\"type\":\"interactive\",\"interactiveType\":\"think\",\"badge\":\"THINK\",\"question\":\"Which data type is best suited for storing whether a player has collected the secret key?\",\"options\":[\"int (Integer)\",\"bool (Boolean: true\\/false)\",\"string (Text)\"],\"correct\":1},{\"type\":\"interactive\",\"interactiveType\":\"try\",\"badge\":\"TRY\",\"title\":\"Target Traversal\",\"goal\":\"Navigate to the designated coordinates to register target completion.\",\"allowedBlocks\":[\"codekid_move\"],\"world\":{\"width\":3,\"height\":1,\"playerStart\":{\"x\":0,\"y\":0},\"playerStartDirection\":\"EAST\",\"target\":{\"x\":2,\"y\":0},\"obstacles\":[]}}]',1,6,'2026-10-11 09:44:20','2026-10-11 09:44:20','teen'),
(16,16,'Changing Variables','Mutation, arithmetic expressions, and assignment operators.','[{\"type\":\"text\",\"badge\":\"LEARN\",\"title\":\"State Mutation & Assignment Operators\",\"body\":\"In programming, <code>=<\\/code> is the <strong>assignment operator<\\/strong>, not mathematical equality.<br><br><code>score = score + 10;<\\/code><br>Evaluates the right-hand side first, then writes the result back into memory.<br><br>In C++ and JavaScript, we use shorthand operators:<br>\\u2022 <code>score += 10;<\\/code> (Add and assign)<br>\\u2022 <code>score++;<\\/code> (Increment by 1)<br>\\u2022 <code>lives--;<\\/code> (Decrement by 1)\"},{\"type\":\"interactive\",\"interactiveType\":\"see\",\"badge\":\"SEE\",\"title\":\"Watch Arithmetic Mutation\",\"body\":\"Watch variable \'score\' mutate: 10 -> 25 -> 50.\",\"commands\":[{\"type\":\"SET_VARIABLE\",\"variable\":\"score\",\"value\":10},{\"type\":\"SET_VARIABLE\",\"variable\":\"score\",\"value\":25},{\"type\":\"SET_VARIABLE\",\"variable\":\"score\",\"value\":50}],\"world\":{\"width\":1,\"height\":1,\"playerStart\":{\"x\":0,\"y\":0},\"playerStartDirection\":\"EAST\",\"target\":{\"x\":-1,\"y\":-1},\"obstacles\":[]}},{\"type\":\"interactive\",\"interactiveType\":\"think\",\"badge\":\"THINK\",\"question\":\"If \'int x = 4; x *= 2; x++;\', what is the final value of x?\",\"options\":[\"8\",\"9\",\"10\"],\"correct\":1},{\"type\":\"interactive\",\"interactiveType\":\"try\",\"badge\":\"TRY\",\"title\":\"Multi-Step Traversal\",\"goal\":\"Use repeated steps to traverse the distance to the goal flag.\",\"allowedBlocks\":[\"codekid_move\",\"codekid_repeat\"],\"world\":{\"width\":4,\"height\":1,\"playerStart\":{\"x\":0,\"y\":0},\"playerStartDirection\":\"EAST\",\"target\":{\"x\":3,\"y\":0},\"obstacles\":[]}}]',1,8,'2026-10-11 09:44:20','2026-10-11 09:44:20','teen'),
(17,17,'Data & Comparisons','Relational operators and evaluating boolean expressions.','[{\"type\":\"text\",\"badge\":\"LEARN\",\"title\":\"Relational Operators\",\"body\":\"Computers make decisions by evaluating <strong>expressions<\\/strong> using relational operators:<br><br>\\u2022 <code>==<\\/code> Equal to (note: two equals signs!)<br>\\u2022 <code>!=<\\/code> Not equal to<br>\\u2022 <code>&gt;<\\/code> Greater than<br>\\u2022 <code>&lt;<\\/code> Less than<br>\\u2022 <code>&gt;=<\\/code> Greater than or equal to<br><br>Every comparison strictly evaluates to either <code>true<\\/code> or <code>false<\\/code>.\"},{\"type\":\"interactive\",\"interactiveType\":\"see\",\"badge\":\"SEE\",\"title\":\"Comparison Evaluation\",\"body\":\"Evaluating (energy > 0) to authorize movement.\",\"commands\":[{\"type\":\"MOVE\"},{\"type\":\"MOVE\"}],\"world\":{\"width\":3,\"height\":1,\"playerStart\":{\"x\":0,\"y\":0},\"playerStartDirection\":\"EAST\",\"target\":{\"x\":2,\"y\":0},\"obstacles\":[]}},{\"type\":\"interactive\",\"interactiveType\":\"think\",\"badge\":\"THINK\",\"question\":\"In C++ and JavaScript, what is the crucial difference between \'x = 5\' and \'x == 5\'?\",\"options\":[\"\'==\' performs comparison; \'=\' performs assignment.\",\"\'=\' performs comparison; \'==\' performs assignment.\",\"They are completely interchangeable.\"],\"correct\":0},{\"type\":\"interactive\",\"interactiveType\":\"try\",\"badge\":\"TRY\",\"title\":\"Guarded Navigation\",\"goal\":\"Advance through the cleared lane to reach the target flag.\",\"allowedBlocks\":[\"codekid_move\",\"codekid_if\"],\"world\":{\"width\":3,\"height\":1,\"playerStart\":{\"x\":0,\"y\":0},\"playerStartDirection\":\"EAST\",\"target\":{\"x\":2,\"y\":0},\"obstacles\":[]}}]',1,7,'2026-10-11 09:44:20','2026-10-11 09:44:20','teen'),
(18,18,'Conditions','Control flow branching with the if statement.','[{\"type\":\"text\",\"badge\":\"LEARN\",\"title\":\"Control Flow Branching\",\"body\":\"Normally code runs sequentially from top to bottom. The <strong>if statement<\\/strong> introduces conditional branching:<br><br><code>if (pathIsClear()) {<br>&nbsp;&nbsp;move();<br>}<\\/code><br><br>The inner block of code only runs if the predicate evaluates to <code>true<\\/code>. If false, the CPU skips the entire block!\"},{\"type\":\"interactive\",\"interactiveType\":\"see\",\"badge\":\"SEE\",\"title\":\"Conditional Guard in Action\",\"body\":\"See how Robo evaluates obstacle proximity before moving.\",\"commands\":[{\"type\":\"IF_CLEAR\",\"body\":[{\"type\":\"MOVE\"}]}],\"world\":{\"width\":3,\"height\":1,\"playerStart\":{\"x\":0,\"y\":0},\"playerStartDirection\":\"EAST\",\"target\":{\"x\":1,\"y\":0},\"obstacles\":[{\"x\":2,\"y\":0}]}},{\"type\":\"interactive\",\"interactiveType\":\"think\",\"badge\":\"THINK\",\"question\":\"Given \'int health = 0;\', will the block \'if (health > 0) { heal(); }\' execute?\",\"options\":[\"No, because 0 > 0 evaluates to false.\",\"Yes, it always executes at least once.\"],\"correct\":0},{\"type\":\"interactive\",\"interactiveType\":\"try\",\"badge\":\"TRY\",\"title\":\"Conditional Obstacle Guard\",\"goal\":\"Use an IF condition to advance only when safe from the obstacle wall.\",\"allowedBlocks\":[\"codekid_move\",\"codekid_if\"],\"world\":{\"width\":3,\"height\":1,\"playerStart\":{\"x\":0,\"y\":0},\"playerStartDirection\":\"EAST\",\"target\":{\"x\":1,\"y\":0},\"obstacles\":[{\"x\":2,\"y\":0}]}}]',1,8,'2026-10-11 09:44:20','2026-10-11 09:44:20','teen'),
(19,19,'Making Decisions','Two-way branching and mutual exclusion with if/else.','[{\"type\":\"text\",\"badge\":\"LEARN\",\"title\":\"Two-Way Branching (if \\/ else)\",\"body\":\"When you have two mutually exclusive paths, use <strong>if ... else<\\/strong>:<br><br><code>if (hasKey) {<br>&nbsp;&nbsp;openDoor();<br>} else {<br>&nbsp;&nbsp;searchRoom();<br>}<\\/code><br><br>Guarantees that exactly one of the two blocks will execute, never both, and never neither!\"},{\"type\":\"interactive\",\"interactiveType\":\"see\",\"badge\":\"SEE\",\"title\":\"Alternative Branch Execution\",\"body\":\"Watch Robo take alternative paths based on obstacle collision detection.\",\"commands\":[{\"type\":\"MOVE\"},{\"type\":\"TURN_RIGHT\"},{\"type\":\"MOVE\"}],\"world\":{\"width\":3,\"height\":3,\"playerStart\":{\"x\":0,\"y\":0},\"playerStartDirection\":\"EAST\",\"target\":{\"x\":1,\"y\":1},\"obstacles\":[{\"x\":2,\"y\":0}]}},{\"type\":\"interactive\",\"interactiveType\":\"think\",\"badge\":\"THINK\",\"question\":\"Can both the \'if\' block and the \'else\' block execute in the same evaluation pass?\",\"options\":[\"Never; they are mutually exclusive.\",\"Yes, if both conditions are met.\"],\"correct\":0},{\"type\":\"interactive\",\"interactiveType\":\"try\",\"badge\":\"TRY\",\"title\":\"Binary Decision Path\",\"goal\":\"Navigate around the blocked cell by executing the alternative turn path.\",\"allowedBlocks\":[\"codekid_move\",\"codekid_turn\",\"codekid_if\"],\"world\":{\"width\":3,\"height\":3,\"playerStart\":{\"x\":0,\"y\":0},\"playerStartDirection\":\"EAST\",\"target\":{\"x\":1,\"y\":1},\"obstacles\":[{\"x\":2,\"y\":0}]}}]',1,8,'2026-10-11 09:44:20','2026-10-11 09:44:20','teen'),
(20,20,'Loops','Iteration mechanics: for and while loop structures.','[{\"type\":\"text\",\"badge\":\"LEARN\",\"title\":\"Iteration & Bounded Loops\",\"body\":\"Loops automate repetitive computational tasks.<br><br>In C++ and JavaScript:<br><code>for (int i = 0; i &lt; 5; i++) {<br>&nbsp;&nbsp;move();<br>}<\\/code><br><br>Three critical components:<br>1. <strong>Initialization:<\\/strong> <code>int i = 0<\\/code> (starting value)<br>2. <strong>Condition:<\\/strong> <code>i &lt; 5<\\/code> (termination test)<br>3. <strong>Update:<\\/strong> <code>i++<\\/code> (advancement step)\"},{\"type\":\"interactive\",\"interactiveType\":\"see\",\"badge\":\"SEE\",\"title\":\"Loop Iteration Counter\",\"body\":\"Watch the loop counter index progress from 0 through 4.\",\"commands\":[{\"type\":\"REPEAT\",\"times\":5,\"body\":[{\"type\":\"MOVE\"}]}],\"world\":{\"width\":6,\"height\":1,\"playerStart\":{\"x\":0,\"y\":0},\"playerStartDirection\":\"EAST\",\"target\":{\"x\":5,\"y\":0},\"obstacles\":[]}},{\"type\":\"interactive\",\"interactiveType\":\"think\",\"badge\":\"THINK\",\"question\":\"In \'for (int i = 0; i < 5; i++)\', how many times does the body execute?\",\"options\":[\"5 times (for i = 0, 1, 2, 3, 4)\",\"4 times\",\"6 times\"],\"correct\":0},{\"type\":\"interactive\",\"interactiveType\":\"try\",\"badge\":\"TRY\",\"title\":\"Bounded Iteration\",\"goal\":\"Use a repeat loop set to 5 to reach the target flag in minimal block statements.\",\"allowedBlocks\":[\"codekid_move\",\"codekid_repeat\"],\"world\":{\"width\":6,\"height\":1,\"playerStart\":{\"x\":0,\"y\":0},\"playerStartDirection\":\"EAST\",\"target\":{\"x\":5,\"y\":0},\"obstacles\":[]}}]',1,8,'2026-10-11 09:44:20','2026-10-11 09:44:20','teen'),
(21,21,'Loops + Variables','The Accumulator Pattern: maintaining state across iterations.','[{\"type\":\"text\",\"badge\":\"LEARN\",\"title\":\"The Accumulator Pattern\",\"body\":\"A classic algorithmic pattern combines loops with variable mutation:<br><br><code>int totalScore = 0;<br>for (int i = 0; i &lt; coins.length; i++) {<br>&nbsp;&nbsp;totalScore += coins[i].value;<br>}<\\/code><br><br>Here, <code>totalScore<\\/code> acts as an <strong>accumulator<\\/strong>, retaining and updating state across every cycle of the loop.\"},{\"type\":\"interactive\",\"interactiveType\":\"see\",\"badge\":\"SEE\",\"title\":\"State Accumulation Trace\",\"body\":\"See the accumulator variable increment dynamically across loop iterations.\",\"commands\":[{\"type\":\"SET_VARIABLE\",\"variable\":\"score\",\"value\":1},{\"type\":\"SET_VARIABLE\",\"variable\":\"score\",\"value\":2},{\"type\":\"SET_VARIABLE\",\"variable\":\"score\",\"value\":3},{\"type\":\"SET_VARIABLE\",\"variable\":\"score\",\"value\":4}],\"world\":{\"width\":1,\"height\":1,\"playerStart\":{\"x\":0,\"y\":0},\"playerStartDirection\":\"EAST\",\"target\":{\"x\":-1,\"y\":-1},\"obstacles\":[]}},{\"type\":\"interactive\",\"interactiveType\":\"think\",\"badge\":\"THINK\",\"question\":\"If \'int total = 0;\' and a loop runs 4 times adding 5 each time, what is \'total\' at termination?\",\"options\":[\"20 (5 * 4)\",\"15\",\"25\"],\"correct\":0},{\"type\":\"interactive\",\"interactiveType\":\"try\",\"badge\":\"TRY\",\"title\":\"Iterative Path Traversal\",\"goal\":\"Use a 4-cycle loop to traverse the grid lane to the target coordinates.\",\"allowedBlocks\":[\"codekid_move\",\"codekid_repeat\"],\"world\":{\"width\":5,\"height\":1,\"playerStart\":{\"x\":0,\"y\":0},\"playerStartDirection\":\"EAST\",\"target\":{\"x\":4,\"y\":0},\"obstacles\":[]}}]',1,9,'2026-10-11 09:44:20','2026-10-11 09:44:20','teen'),
(22,22,'Nested Logic','Composite structures: conditional evaluation inside loop bodies.','[{\"type\":\"text\",\"badge\":\"LEARN\",\"title\":\"Nesting: Code Inside Code\",\"body\":\"Placing an <strong>if statement inside a loop<\\/strong> creates adaptive control flow:<br><br><code>for (int i = 0; i &lt; 10; i++) {<br>&nbsp;&nbsp;if (pathIsClear()) {<br>&nbsp;&nbsp;&nbsp;&nbsp;move();<br>&nbsp;&nbsp;}<br>}<\\/code><br><br>On every single iteration, the condition is re-evaluated with current environmental data.\"},{\"type\":\"interactive\",\"interactiveType\":\"see\",\"badge\":\"SEE\",\"title\":\"Adaptive Scanner Loop\",\"body\":\"Watch Robo advance only when sensor evaluation passes inside the loop.\",\"commands\":[{\"type\":\"REPEAT\",\"times\":3,\"body\":[{\"type\":\"IF_CLEAR\",\"body\":[{\"type\":\"MOVE\"}]}]}],\"world\":{\"width\":4,\"height\":1,\"playerStart\":{\"x\":0,\"y\":0},\"playerStartDirection\":\"EAST\",\"target\":{\"x\":2,\"y\":0},\"obstacles\":[{\"x\":3,\"y\":0}]}},{\"type\":\"interactive\",\"interactiveType\":\"think\",\"badge\":\"THINK\",\"question\":\"Why is nesting an IF statement inside a loop considered adaptive programming?\",\"options\":[\"Because conditions can change on every iteration, dynamically steering behavior.\",\"Because it makes the CPU compile faster.\"],\"correct\":0},{\"type\":\"interactive\",\"interactiveType\":\"try\",\"badge\":\"TRY\",\"title\":\"Construct Nested Logic\",\"goal\":\"Nest an IF condition inside a REPEAT loop to navigate safely to the flag without collision.\",\"allowedBlocks\":[\"codekid_move\",\"codekid_if\",\"codekid_repeat\"],\"world\":{\"width\":4,\"height\":1,\"playerStart\":{\"x\":0,\"y\":0},\"playerStartDirection\":\"EAST\",\"target\":{\"x\":2,\"y\":0},\"obstacles\":[{\"x\":3,\"y\":0}]}}]',1,10,'2026-10-11 09:44:20','2026-10-11 09:44:20','teen'),
(23,23,'Functions','Procedural abstraction: subroutines, reusability, and the DRY principle.','[{\"type\":\"text\",\"badge\":\"LEARN\",\"title\":\"Functions and Procedural Abstraction\",\"body\":\"<strong>Don\'t Repeat Yourself (DRY)<\\/strong> is a core software engineering principle.<br><br>A <strong>function<\\/strong> encapsulates a series of statements into a reusable named callable unit:<br><br><code>void navigateCorner() {<br>&nbsp;&nbsp;move();<br>&nbsp;&nbsp;turnRight();<br>&nbsp;&nbsp;move();<br>}<\\/code><br><br>Now calling <code>navigateCorner();<\\/code> executes all 3 commands under one clean abstraction.\"},{\"type\":\"interactive\",\"interactiveType\":\"see\",\"badge\":\"SEE\",\"title\":\"Reusable Routine Execution\",\"body\":\"Watch a repeated modular sequence navigate a stepped path.\",\"commands\":[{\"type\":\"MOVE\"},{\"type\":\"TURN_RIGHT\"},{\"type\":\"MOVE\"},{\"type\":\"TURN_LEFT\"},{\"type\":\"MOVE\"}],\"world\":{\"width\":3,\"height\":3,\"playerStart\":{\"x\":0,\"y\":0},\"playerStartDirection\":\"EAST\",\"target\":{\"x\":2,\"y\":1},\"obstacles\":[{\"x\":1,\"y\":0}]}},{\"type\":\"interactive\",\"interactiveType\":\"think\",\"badge\":\"THINK\",\"question\":\"What is the primary architectural benefit of decomposing code into functions?\",\"options\":[\"Code reusability, readability, and modular maintenance.\",\"Functions guarantee 0% memory usage.\"],\"correct\":0},{\"type\":\"interactive\",\"interactiveType\":\"try\",\"badge\":\"TRY\",\"title\":\"Stepped Pathfinding\",\"goal\":\"Combine movement and turns in sequence to reach the destination flag.\",\"allowedBlocks\":[\"codekid_move\",\"codekid_turn\"],\"world\":{\"width\":3,\"height\":3,\"playerStart\":{\"x\":0,\"y\":0},\"playerStartDirection\":\"EAST\",\"target\":{\"x\":2,\"y\":1},\"obstacles\":[{\"x\":1,\"y\":0}]}}]',1,8,'2026-10-11 09:44:20','2026-10-11 09:44:20','teen'),
(24,24,'Debugging','Diagnosing logic errors, off-by-one bugs, and tracing state changes.','[{\"type\":\"text\",\"badge\":\"LEARN\",\"title\":\"Logic Errors & Off-By-One Bugs\",\"body\":\"Errors in code fall into three main categories:<br><br>1. <strong>Syntax Errors:<\\/strong> Typos that violate language grammar (caught by compiler).<br>2. <strong>Runtime Errors:<\\/strong> Crashes during execution (e.g., division by zero).<br>3. <strong>Logic Errors:<\\/strong> Code runs fine, but produces the WRONG output!<br><br>The classic logic error is the <strong>Off-By-One Error (OBOE)<\\/strong>, where a loop runs one iteration too many or too few.\"},{\"type\":\"interactive\",\"interactiveType\":\"see\",\"badge\":\"SEE\",\"title\":\"Trace the Off-By-One Bug\",\"body\":\"Watch a loop stopping 1 unit short of the goal, and see the corrected 3-iteration run.\",\"commands\":[{\"type\":\"REPEAT\",\"times\":3,\"body\":[{\"type\":\"MOVE\"}]}],\"world\":{\"width\":4,\"height\":1,\"playerStart\":{\"x\":0,\"y\":0},\"playerStartDirection\":\"EAST\",\"target\":{\"x\":3,\"y\":0},\"obstacles\":[]}},{\"type\":\"interactive\",\"interactiveType\":\"think\",\"badge\":\"THINK\",\"question\":\"What causes an Off-By-One logic error?\",\"options\":[\"An incorrect boundary comparison or loop limit (e.g. < instead of <=).\",\"The computer losing internet connectivity.\"],\"correct\":0},{\"type\":\"interactive\",\"interactiveType\":\"try\",\"badge\":\"TRY\",\"title\":\"Debug the Loop Bound\",\"goal\":\"The loop is initialized to 2 iterations, stopping 1 unit short. Change it to 3 to fix the bug!\",\"allowedBlocks\":[\"codekid_move\",\"codekid_repeat\"],\"initialBlocks\":\"<xml><block type=\\\"codekid_repeat\\\"><field name=\\\"TIMES\\\">2<\\/field><statement name=\\\"DO\\\"><block type=\\\"codekid_move\\\"><\\/block><\\/statement><\\/block><\\/xml>\",\"world\":{\"width\":4,\"height\":1,\"playerStart\":{\"x\":0,\"y\":0},\"playerStartDirection\":\"EAST\",\"target\":{\"x\":3,\"y\":0},\"obstacles\":[]}}]',1,10,'2026-10-11 09:44:20','2026-10-11 09:44:20','teen'),
(25,25,'Algorithms','Comparing solution efficiency, Big-O concepts, and optimization.','[{\"type\":\"text\",\"badge\":\"LEARN\",\"title\":\"Algorithmic Complexity & Optimization\",\"body\":\"Two different algorithms can solve the same problem, but one can be far more efficient than the other.<br><br>We evaluate algorithms based on:<br>\\u2022 <strong>Time Complexity:<\\/strong> How execution time scales with input size.<br>\\u2022 <strong>Space Complexity:<\\/strong> How memory consumption scales.<br><br>Writing 10 separate blocks vs 1 loop block produces vastly superior code maintainability and efficiency.\"},{\"type\":\"interactive\",\"interactiveType\":\"see\",\"badge\":\"SEE\",\"title\":\"Optimized Loop vs Raw Sequence\",\"body\":\"Compare 4 raw MOVE commands with 1 loop block.\",\"commands\":[{\"type\":\"REPEAT\",\"times\":4,\"body\":[{\"type\":\"MOVE\"}]}],\"world\":{\"width\":5,\"height\":1,\"playerStart\":{\"x\":0,\"y\":0},\"playerStartDirection\":\"EAST\",\"target\":{\"x\":4,\"y\":0},\"obstacles\":[]}},{\"type\":\"interactive\",\"interactiveType\":\"think\",\"badge\":\"THINK\",\"question\":\"Why is \'for (int i=0; i<100; i++) move();\' preferred over 100 copy-pasted \'move();\' lines?\",\"options\":[\"Far less code to maintain, smaller binary size, and zero code duplication.\",\"Because copy-pasted code runs faster.\"],\"correct\":0},{\"type\":\"interactive\",\"interactiveType\":\"try\",\"badge\":\"TRY\",\"title\":\"Construct the Optimal Solution\",\"goal\":\"Use a loop structure to solve the 4-step path with maximum block efficiency.\",\"allowedBlocks\":[\"codekid_move\",\"codekid_repeat\"],\"world\":{\"width\":5,\"height\":1,\"playerStart\":{\"x\":0,\"y\":0},\"playerStartDirection\":\"EAST\",\"target\":{\"x\":4,\"y\":0},\"obstacles\":[]}}]',1,9,'2026-10-11 09:44:20','2026-10-11 09:44:20','teen'),
(26,26,'From Blocks to Code','Translating visual syntax trees to typed C++ and JavaScript code.','[{\"type\":\"text\",\"badge\":\"LEARN\",\"title\":\"Abstract Syntax Trees (AST)\",\"body\":\"Visual programming blocks aren\'t a toy \\u2014 they are a visual representation of an <strong>Abstract Syntax Tree (AST)<\\/strong>!<br><br>A REPEAT block directly compiles to:<br><code>for (int i = 0; i &lt; times; i++) { ... }<\\/code><br><br>An IF block directly compiles to:<br><code>if (condition) { ... }<\\/code><br><br>In this lesson, inspect the generated textual code as you arrange your blocks.\"},{\"type\":\"interactive\",\"interactiveType\":\"blocks_to_code\",\"badge\":\"SEE\",\"title\":\"Live Code Generation\",\"goal\":\"Snap blocks into place and watch actual C++ \\/ JavaScript syntax generate in real time!\",\"allowedBlocks\":[\"codekid_move\",\"codekid_repeat\",\"codekid_turn\"],\"world\":{\"width\":4,\"height\":1,\"playerStart\":{\"x\":0,\"y\":0},\"playerStartDirection\":\"EAST\",\"target\":{\"x\":3,\"y\":0},\"obstacles\":[]}},{\"type\":\"interactive\",\"interactiveType\":\"think\",\"badge\":\"THINK\",\"question\":\"In textual programming languages like C++ and Java, what characters enclose code blocks?\",\"options\":[\"Curly braces { }\",\"Square brackets [ ]\",\"Angle brackets < >\"],\"correct\":0},{\"type\":\"interactive\",\"interactiveType\":\"try\",\"badge\":\"TRY\",\"title\":\"Generate & Execute Code\",\"goal\":\"Build an algorithm using a loop to reach the target, verifying the generated code output.\",\"allowedBlocks\":[\"codekid_move\",\"codekid_repeat\"],\"world\":{\"width\":4,\"height\":1,\"playerStart\":{\"x\":0,\"y\":0},\"playerStartDirection\":\"EAST\",\"target\":{\"x\":3,\"y\":0},\"obstacles\":[]}}]',1,12,'2026-10-11 09:44:20','2026-10-11 09:44:20','teen'),
(27,27,'Code Lab','Synthesizing multi-variable logic and loops in an open-ended programming sandbox.','[{\"type\":\"text\",\"badge\":\"LEARN\",\"title\":\"Software Architecture in Code Lab\",\"body\":\"When solving complex software challenges, developers synthesize multiple concepts simultaneously:<br><br>\\u2022 Sequential coordinate pathing<br>\\u2022 Conditional obstacle avoidance<br>\\u2022 Iterative loops for distance traversal<br><br>Plan your architecture before writing execution steps.\"},{\"type\":\"interactive\",\"interactiveType\":\"see\",\"badge\":\"SEE\",\"title\":\"Complex Arena Simulation\",\"body\":\"Observe an algorithm coordinating loops and turns through obstacles.\",\"commands\":[{\"type\":\"REPEAT\",\"times\":3,\"body\":[{\"type\":\"MOVE\"}]},{\"type\":\"TURN_RIGHT\"},{\"type\":\"REPEAT\",\"times\":3,\"body\":[{\"type\":\"MOVE\"}]}],\"world\":{\"width\":4,\"height\":4,\"playerStart\":{\"x\":0,\"y\":0},\"playerStartDirection\":\"EAST\",\"target\":{\"x\":3,\"y\":3},\"obstacles\":[{\"x\":1,\"y\":0},{\"x\":2,\"y\":2}]}},{\"type\":\"interactive\",\"interactiveType\":\"think\",\"badge\":\"THINK\",\"question\":\"When debugging a multi-stage program with loops and turns, what is the best strategy?\",\"options\":[\"Test and verify each movement segment incrementally.\",\"Change everything at once without testing.\"],\"correct\":0},{\"type\":\"interactive\",\"interactiveType\":\"try\",\"badge\":\"TRY\",\"title\":\"Arena Navigation\",\"goal\":\"Navigate the arena around obstacle barriers to reach the target flag.\",\"allowedBlocks\":[\"codekid_move\",\"codekid_turn\",\"codekid_repeat\",\"codekid_if\"],\"world\":{\"width\":4,\"height\":4,\"playerStart\":{\"x\":0,\"y\":0},\"playerStartDirection\":\"EAST\",\"target\":{\"x\":3,\"y\":3},\"obstacles\":[{\"x\":1,\"y\":0},{\"x\":2,\"y\":2}]}}]',1,15,'2026-10-11 09:44:20','2026-10-11 09:44:20','teen'),
(28,28,'Final Programming Lesson','Capstone engineering challenge testing full computational thinking.','[{\"type\":\"text\",\"badge\":\"LEARN\",\"title\":\"Teen Capstone: The Master Labyrinth\",\"body\":\"You have mastered the foundations of computational engineering:<br><br>\\u2714\\ufe0f Computer architecture & the IPO model<br>\\u2714\\ufe0f Formal algorithms & deterministic sequences<br>\\u2714\\ufe0f Variables, data types, and state mutation<br>\\u2714\\ufe0f Relational comparisons & boolean logic<br>\\u2714\\ufe0f Control flow branching (if \\/ else)<br>\\u2714\\ufe0f Bounded loops & the accumulator pattern<br>\\u2714\\ufe0f Nested logic & procedural abstraction<br>\\u2714\\ufe0f Debugging methodologies<br>\\u2714\\ufe0f Abstract Syntax Trees & code generation<br><br>Now solve the ultimate labyrinth challenge!\"},{\"type\":\"interactive\",\"interactiveType\":\"see\",\"badge\":\"SEE\",\"title\":\"Master Solution Preview\",\"body\":\"Preview the labyrinth navigation solution.\",\"commands\":[{\"type\":\"REPEAT\",\"times\":4,\"body\":[{\"type\":\"MOVE\"}]},{\"type\":\"TURN_RIGHT\"},{\"type\":\"REPEAT\",\"times\":4,\"body\":[{\"type\":\"MOVE\"}]}],\"world\":{\"width\":5,\"height\":5,\"playerStart\":{\"x\":0,\"y\":0},\"playerStartDirection\":\"EAST\",\"target\":{\"x\":4,\"y\":4},\"obstacles\":[{\"x\":1,\"y\":0},{\"x\":1,\"y\":1},{\"x\":2,\"y\":3}]}},{\"type\":\"interactive\",\"interactiveType\":\"think\",\"badge\":\"THINK\",\"question\":\"What is the core essence of computational thinking in software engineering?\",\"options\":[\"Decomposing complex problems into algorithms, patterns, and logic.\",\"Typing code as quickly as possible.\"],\"correct\":0},{\"type\":\"interactive\",\"interactiveType\":\"try\",\"badge\":\"TRY\",\"title\":\"The Master Labyrinth Challenge\",\"goal\":\"Engineer the complete navigation algorithm through the labyrinth to the graduation flag!\",\"allowedBlocks\":[\"codekid_move\",\"codekid_turn\",\"codekid_repeat\",\"codekid_if\"],\"world\":{\"width\":5,\"height\":5,\"playerStart\":{\"x\":0,\"y\":0},\"playerStartDirection\":\"EAST\",\"target\":{\"x\":4,\"y\":4},\"obstacles\":[{\"x\":1,\"y\":0},{\"x\":1,\"y\":1},{\"x\":2,\"y\":3},{\"x\":3,\"y\":4}]}}]',1,20,'2026-10-11 09:44:20','2026-10-11 09:44:20','teen');
/*!40000 ALTER TABLE `lessons` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `levels`
--

DROP TABLE IF EXISTS `levels`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `levels` (
  `id` bigint(20) unsigned NOT NULL AUTO_INCREMENT,
  `name` varchar(255) NOT NULL,
  `description` text DEFAULT NULL,
  `difficulty` varchar(255) NOT NULL DEFAULT 'easy',
  `age_group` varchar(20) NOT NULL DEFAULT 'kid',
  `order` int(11) NOT NULL DEFAULT 0,
  `is_active` tinyint(1) NOT NULL DEFAULT 1,
  `created_at` timestamp NULL DEFAULT NULL,
  `updated_at` timestamp NULL DEFAULT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=29 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `levels`
--

LOCK TABLES `levels` WRITE;
/*!40000 ALTER TABLE `levels` DISABLE KEYS */;
INSERT INTO `levels` VALUES
(1,'Level 1: What Is Coding?','Learn what a program is and how robots follow instructions.','easy','kid',1,1,'2026-10-11 09:44:20','2026-10-11 09:44:20'),
(2,'Level 2: Give Me Commands','Discover why the order of instructions matters.','easy','kid',2,1,'2026-10-11 09:44:20','2026-10-11 09:44:20'),
(3,'Level 3: Move & Turn','Control Robo\'s movement and directions on the grid.','easy','kid',3,1,'2026-10-11 09:44:20','2026-10-11 09:44:20'),
(4,'Level 4: Repeat It','Learn why repeating commands saves time and typing.','easy','kid',4,1,'2026-10-11 09:44:20','2026-10-11 09:44:20'),
(5,'Level 5: Loops','Master the Repeat loop block to run commands multiple times.','medium','kid',5,1,'2026-10-11 09:44:20','2026-10-11 09:44:20'),
(6,'Level 6: Make a Choice','Introduce IF conditions so Robo can make smart choices.','medium','kid',6,1,'2026-10-11 09:44:20','2026-10-11 09:44:20'),
(7,'Level 7: True or False','Understand Boolean decisions: yes or no, true or false.','medium','kid',7,1,'2026-10-11 09:44:20','2026-10-11 09:44:20'),
(8,'Level 8: Remember Things','Discover variables as friendly memory boxes for data.','medium','kid',8,1,'2026-10-11 09:44:20','2026-10-11 09:44:20'),
(9,'Level 9: Score & Counters','Change variable values to count stars and score points.','medium','kid',9,1,'2026-10-11 09:44:20','2026-10-11 09:44:20'),
(10,'Level 10: Find the Bug','Become a bug detective by finding and fixing mistakes in code.','hard','kid',10,1,'2026-10-11 09:44:20','2026-10-11 09:44:20'),
(11,'Level 11: Build an Algorithm','Combine steps into a complete problem-solving recipe.','hard','kid',11,1,'2026-10-11 09:44:20','2026-10-11 09:44:20'),
(12,'Level 12: Final Lesson','The grand graduation adventure combining everything you learned!','hard','kid',12,1,'2026-10-11 09:44:20','2026-10-11 09:44:20'),
(13,'Level 1: How Programs Work','Explore the IPO model: Input, Processing, and Output execution.','easy','teen',1,1,'2026-10-11 09:44:20','2026-10-11 09:44:20'),
(14,'Level 2: Algorithms & Sequences','Formal algorithm specification, deterministic execution, and step efficiency.','easy','teen',2,1,'2026-10-11 09:44:20','2026-10-11 09:44:20'),
(15,'Level 3: Variables','Memory allocation, data types (int, float, bool, string), and initialization.','easy','teen',3,1,'2026-10-11 09:44:20','2026-10-11 09:44:20'),
(16,'Level 4: Changing Variables','State mutation, arithmetic operations, and shorthand assignment operators.','easy','teen',4,1,'2026-10-11 09:44:20','2026-10-11 09:44:20'),
(17,'Level 5: Data & Comparisons','Relational operators (==, !=, <, >, <=, >=) and boolean expressions.','medium','teen',5,1,'2026-10-11 09:44:20','2026-10-11 09:44:20'),
(18,'Level 6: Conditions','Control flow branching using the if (condition) statement.','medium','teen',6,1,'2026-10-11 09:44:20','2026-10-11 09:44:20'),
(19,'Level 7: Making Decisions','Two-way mutual exclusion and fallback paths with if/else statements.','medium','teen',7,1,'2026-10-11 09:44:20','2026-10-11 09:44:20'),
(20,'Level 8: Loops','Iteration mechanics: bounded loops, counter variables, and loop conditions.','medium','teen',8,1,'2026-10-11 09:44:20','2026-10-11 09:44:20'),
(21,'Level 9: Loops + Variables','The Accumulator Pattern: maintaining state and running totals across iterations.','medium','teen',9,1,'2026-10-11 09:44:20','2026-10-11 09:44:20'),
(22,'Level 10: Nested Logic','Composite structures: conditional evaluation inside loop bodies.','hard','teen',10,1,'2026-10-11 09:44:20','2026-10-11 09:44:20'),
(23,'Level 11: Functions','Procedural abstraction: subroutines, reusability, and the DRY principle.','hard','teen',11,1,'2026-10-11 09:44:20','2026-10-11 09:44:20'),
(24,'Level 12: Debugging','Diagnosing logic errors, off-by-one bugs, and tracing state changes.','hard','teen',12,1,'2026-10-11 09:44:20','2026-10-11 09:44:20'),
(25,'Level 13: Algorithms','Algorithm efficiency, Big-O concepts, and finding optimal solutions.','hard','teen',13,1,'2026-10-11 09:44:20','2026-10-11 09:44:20'),
(26,'Level 14: From Blocks to Code','Connecting visual Abstract Syntax Trees to typed C++ and JavaScript code.','hard','teen',14,1,'2026-10-11 09:44:20','2026-10-11 09:44:20'),
(27,'Level 15: Code Lab','Synthesizing multi-variable logic and loops in an open-ended programming sandbox.','hard','teen',15,1,'2026-10-11 09:44:20','2026-10-11 09:44:20'),
(28,'Level 16: Final Programming Lesson','Capstone engineering challenge testing full computational thinking.','hard','teen',16,1,'2026-10-11 09:44:20','2026-10-11 09:44:20');
/*!40000 ALTER TABLE `levels` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `migrations`
--

DROP TABLE IF EXISTS `migrations`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `migrations` (
  `id` int(10) unsigned NOT NULL AUTO_INCREMENT,
  `migration` varchar(255) NOT NULL,
  `batch` int(11) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=24 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `migrations`
--

LOCK TABLES `migrations` WRITE;
/*!40000 ALTER TABLE `migrations` DISABLE KEYS */;
INSERT INTO `migrations` VALUES
(1,'0001_01_01_000000_create_users_table',1),
(2,'0001_01_01_000001_create_cache_table',1),
(3,'0001_01_01_000002_create_jobs_table',1),
(4,'2026_09_09_195101_create_personal_access_tokens_table',1),
(5,'2026_09_09_205829_create_child_profiles_table',1),
(6,'2026_09_09_205830_create_levels_table',1),
(7,'2026_09_09_205831_create_lessons_table',1),
(8,'2026_09_09_205832_create_challenges_table',1),
(9,'2026_09_09_205833_create_challenge_attempts_table',1),
(10,'2026_09_09_205834_create_projects_table',1),
(11,'2026_09_09_205835_create_project_blocks_table',1),
(12,'2026_09_09_205836_create_achievements_table',1),
(13,'2026_09_09_205837_create_user_achievements_table',1),
(14,'2026_09_09_205838_create_progress_table',1),
(15,'2026_09_10_105650_add_age_group_to_users',2),
(16,'2026_09_11_165635_create_code_game_progress_table',3),
(17,'2026_09_13_180046_add_lesson_tracking_and_age_group',4),
(18,'2026_09_20_152141_add_type_to_challenges_table',5),
(19,'2026_10_04_192158_add_project_type_to_projects_table',6),
(20,'2026_10_11_103942_update_age_group_column_on_users_and_lessons_table',7),
(21,'2026_10_11_133500_add_age_group_to_levels_table',8),
(22,'2026_10_11_172000_create_certificates_and_journey_progress_table',9),
(23,'2026_10_25_100000_add_is_demo_to_users_table',10);
/*!40000 ALTER TABLE `migrations` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `password_reset_tokens`
--

DROP TABLE IF EXISTS `password_reset_tokens`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `password_reset_tokens` (
  `email` varchar(255) NOT NULL,
  `token` varchar(255) NOT NULL,
  `created_at` timestamp NULL DEFAULT NULL,
  PRIMARY KEY (`email`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `password_reset_tokens`
--

LOCK TABLES `password_reset_tokens` WRITE;
/*!40000 ALTER TABLE `password_reset_tokens` DISABLE KEYS */;
/*!40000 ALTER TABLE `password_reset_tokens` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `personal_access_tokens`
--

DROP TABLE IF EXISTS `personal_access_tokens`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `personal_access_tokens` (
  `id` bigint(20) unsigned NOT NULL AUTO_INCREMENT,
  `tokenable_type` varchar(255) NOT NULL,
  `tokenable_id` bigint(20) unsigned NOT NULL,
  `name` text NOT NULL,
  `token` varchar(64) NOT NULL,
  `abilities` text DEFAULT NULL,
  `last_used_at` timestamp NULL DEFAULT NULL,
  `expires_at` timestamp NULL DEFAULT NULL,
  `created_at` timestamp NULL DEFAULT NULL,
  `updated_at` timestamp NULL DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `personal_access_tokens_token_unique` (`token`),
  KEY `personal_access_tokens_tokenable_type_tokenable_id_index` (`tokenable_type`,`tokenable_id`),
  KEY `personal_access_tokens_expires_at_index` (`expires_at`)
) ENGINE=InnoDB AUTO_INCREMENT=127 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `personal_access_tokens`
--

LOCK TABLES `personal_access_tokens` WRITE;
/*!40000 ALTER TABLE `personal_access_tokens` DISABLE KEYS */;
INSERT INTO `personal_access_tokens` VALUES
(11,'App\\Models\\User',5,'auth_token','a3dff524d0172508a1c470f83c23238e2886b33e4ce4761d21ab697289d7fe94','[\"*\"]','2026-09-12 11:30:45',NULL,'2026-09-11 15:54:29','2026-09-12 11:30:45'),
(13,'App\\Models\\User',5,'auth_token','2c3d5be51e56bf25286a906d587b01b692888238c93e9f88e4df008ef3a22bbc','[\"*\"]','2026-09-13 06:25:01',NULL,'2026-09-12 17:48:30','2026-09-13 06:25:01'),
(17,'App\\Models\\User',5,'auth_token','43630f3ae16cb7148e12d28c027dacbcec49bcf53c86609bacca9b1efae71241','[\"*\"]','2026-09-18 07:28:48',NULL,'2026-09-17 15:09:22','2026-09-18 07:28:48'),
(20,'App\\Models\\User',5,'auth_token','41b4d41a866a47812090bbb84c5ed455aab0a60f21720754337aea3811917b25','[\"*\"]','2026-09-24 09:46:25',NULL,'2026-09-22 09:28:22','2026-09-24 09:46:25'),
(21,'App\\Models\\User',5,'auth_token','a63c63a5fb36e9b7c95cc72d299a2f9e657aa5031d2e54c0ffc7cadc32d532fc','[\"*\"]','2026-10-06 12:31:36',NULL,'2026-10-04 17:09:59','2026-10-06 12:31:36'),
(22,'App\\Models\\User',7,'auth_token','ded9d195d6e8514a1f617b6c7eacc106681227ac7aa419d454f07ebc3a678681','[\"*\"]','2026-10-11 08:41:57',NULL,'2026-10-06 07:06:48','2026-10-11 08:41:57'),
(25,'App\\Models\\User',8,'auth_token','8cb190bcefed6072f6e83bd5e1e1e9181dc4b4bec2bf445e6e8b3e83c42963a9','[\"*\"]',NULL,NULL,'2026-10-11 09:02:43','2026-10-11 09:02:43'),
(26,'App\\Models\\User',9,'auth_token','8237eaf59fbce44fd444636aa962f105dfcd8f0e731a4f3b404571390450cbaf','[\"*\"]',NULL,NULL,'2026-10-11 09:02:43','2026-10-11 09:02:43'),
(27,'App\\Models\\User',8,'auth_token','e69f4123fe62a78a97eed2dec60438511a3d9546a8c61a070008206e4cd6a338','[\"*\"]','2026-10-11 09:02:46',NULL,'2026-10-11 09:02:44','2026-10-11 09:02:46'),
(28,'App\\Models\\User',9,'auth_token','ed056fae822cf3f9c9ebf56caaf5c428977885b7695e9ba9e7ceff1c7dd3e2f3','[\"*\"]','2026-10-11 09:02:47',NULL,'2026-10-11 09:02:45','2026-10-11 09:02:47'),
(29,'App\\Models\\User',10,'auth_token','ea7764e3616305ee37d8c234829db34e26b4e9dc863e61ba869b365327095dc2','[\"*\"]','2026-10-11 09:45:01',NULL,'2026-10-11 09:44:55','2026-10-11 09:45:01'),
(30,'App\\Models\\User',11,'auth_token','1a79171008e224d37bacc2ae4cf023f7201dea2bb721ca86d796aca5612b15ed','[\"*\"]','2026-10-11 09:44:59',NULL,'2026-10-11 09:44:56','2026-10-11 09:44:59'),
(31,'App\\Models\\User',12,'auth_token','8a2be482723f120bc9420f2d87447ce54dcaee533130e73b329168d5e23fd3e7','[\"*\"]','2026-10-11 09:46:26',NULL,'2026-10-11 09:46:20','2026-10-11 09:46:26'),
(32,'App\\Models\\User',13,'auth_token','0c858af6a010fa526bd39e0a1a96a15e4915b99352aafd95f2d1b2716a28d881','[\"*\"]','2026-10-11 09:46:27',NULL,'2026-10-11 09:46:21','2026-10-11 09:46:27'),
(33,'App\\Models\\User',5,'auth_token','f5ee70cea1eee47e261f744c15aa7fd41d4d1fcc4cb089c41a9b96502d6fa9f4','[\"*\"]','2026-10-11 09:49:33',NULL,'2026-10-11 09:49:28','2026-10-11 09:49:33'),
(34,'App\\Models\\User',6,'auth_token','e1cfb63f426375f778f7e362cfc14aba77a13b8bdc3b64ea4473c69445baa628','[\"*\"]','2026-10-11 09:49:33',NULL,'2026-10-11 09:49:30','2026-10-11 09:49:33'),
(35,'App\\Models\\User',1,'auth_token','acae8032772478564f16bc29a326a84b79a6af16c5229a60d7352e234baafb2d','[\"*\"]',NULL,NULL,'2026-10-11 11:43:26','2026-10-11 11:43:26'),
(36,'App\\Models\\User',1,'auth_token','fb634f24aab98a1739c62bf6173c696c4096fbff748bdd1a80966bb9b6d712bf','[\"*\"]',NULL,NULL,'2026-10-11 11:43:27','2026-10-11 11:43:27'),
(37,'App\\Models\\User',3,'auth_token','e7c767302f21d6daf3c17c73a822954a8b08ff2e00d9821a1e0f16f51edd9da9','[\"*\"]',NULL,NULL,'2026-10-11 11:43:27','2026-10-11 11:43:27'),
(38,'App\\Models\\User',3,'auth_token','f563b29bf0049f06a07134d5d471d0bca986afa4a3d076ee1bb224dac0a10266','[\"*\"]',NULL,NULL,'2026-10-11 11:43:28','2026-10-11 11:43:28'),
(39,'App\\Models\\User',5,'auth_token','6ac34bc68cdc6a819c49073bf3bf7e528f31d5692c8e5669b2f45cac54513b23','[\"*\"]',NULL,NULL,'2026-10-11 11:43:28','2026-10-11 11:43:28'),
(40,'App\\Models\\User',6,'auth_token','c543c67c7f8763fd8e84a40a92af7fffbe0229223e4de0d355c9f0b571ccbbf2','[\"*\"]',NULL,NULL,'2026-10-11 11:43:29','2026-10-11 11:43:29'),
(41,'App\\Models\\User',7,'auth_token','15904b609b1897956e444c7cb0efa3197d1323187b3e9c892e976f41c509f689','[\"*\"]',NULL,NULL,'2026-10-11 11:43:29','2026-10-11 11:43:29'),
(42,'App\\Models\\User',7,'auth_token','93db2393a7fee7d5dca3177ee23c322614269b0e16fefa4321995056bc0e642f','[\"*\"]',NULL,NULL,'2026-10-11 11:43:30','2026-10-11 11:43:30'),
(43,'App\\Models\\User',1,'auth_token','4637038aca0806511bd63c5da5f0a99bef9f52023f413c1112d2b2ec757ea151','[\"*\"]',NULL,NULL,'2026-10-11 11:44:08','2026-10-11 11:44:08'),
(44,'App\\Models\\User',1,'auth_token','850a2b3cb5982191dd48f33cd08ab0e29b1bd57e7dddb8906cc8765669f90ad0','[\"*\"]',NULL,NULL,'2026-10-11 11:44:09','2026-10-11 11:44:09'),
(45,'App\\Models\\User',3,'auth_token','538a02945f1900cb6c62dbd0c3b76242c5356c26a86cc321df699d4bd00c5c7b','[\"*\"]',NULL,NULL,'2026-10-11 11:44:09','2026-10-11 11:44:09'),
(46,'App\\Models\\User',3,'auth_token','0207dc8e1f7a6f37da4655597be24629358da11ae7374f849933b9fdc141806f','[\"*\"]',NULL,NULL,'2026-10-11 11:44:10','2026-10-11 11:44:10'),
(47,'App\\Models\\User',5,'auth_token','6f39bd9293f3ef7ef8001fde6269736912bf499f4f452f01b1886a233b3f52aa','[\"*\"]',NULL,NULL,'2026-10-11 11:44:10','2026-10-11 11:44:10'),
(48,'App\\Models\\User',6,'auth_token','458f685d51d57c8196f4111732a2eaad1f57046bd8813935b9c96113cfc482ba','[\"*\"]',NULL,NULL,'2026-10-11 11:44:11','2026-10-11 11:44:11'),
(49,'App\\Models\\User',7,'auth_token','39899aea29a99d7c9234cce80c1c0b0220b88865e9272100f4c3878a3293dd5e','[\"*\"]',NULL,NULL,'2026-10-11 11:44:11','2026-10-11 11:44:11'),
(50,'App\\Models\\User',7,'auth_token','b09f78a67c5ef374235b550e1e82198a4beab3593640f3bfff8c209b7c8b54fb','[\"*\"]',NULL,NULL,'2026-10-11 11:44:12','2026-10-11 11:44:12'),
(51,'App\\Models\\User',7,'auth_token','b1aec5048c2f389325818b05399cdde6ac33c15f9db0927c153e69778fedcbba','[\"*\"]',NULL,NULL,'2026-10-11 11:44:12','2026-10-11 11:44:12'),
(54,'App\\Models\\User',5,'auth_token','dd21b3f228c84f06534798663bbdc949d709661f45616c25f394cd2c4038042b','[\"*\"]','2026-10-11 15:28:49',NULL,'2026-10-11 15:27:35','2026-10-11 15:28:49'),
(60,'App\\Models\\User',25,'auth_token','6ff21d9ec937c01074ca1739231676685ca840d86fd20e8bb7f31715e82bae60','[\"*\"]','2026-10-22 12:44:48',NULL,'2026-10-22 12:42:22','2026-10-22 12:44:48'),
(61,'App\\Models\\User',25,'auth_token','bfa4b57a5b6c8927499ab9af4e68db0f1d1d892e9b96ab10e8f480b647d261fc','[\"*\"]','2026-10-22 12:54:13',NULL,'2026-10-22 12:54:04','2026-10-22 12:54:13'),
(62,'App\\Models\\User',25,'auth_token','9384c3edbcd8a504ee7149d78c0dd47e5bef3e2b3f7b73500eae7adeba75d381','[\"*\"]','2026-10-22 13:07:15',NULL,'2026-10-22 13:07:09','2026-10-22 13:07:15'),
(63,'App\\Models\\User',25,'auth_token','4c144d086a56a4d7f6943e288608f7d77f6093986de85fb653443db599bf6175','[\"*\"]','2026-10-22 13:12:04',NULL,'2026-10-22 13:11:59','2026-10-22 13:12:04'),
(64,'App\\Models\\User',25,'auth_token','7115fe9928c9de7689c02ce28ef5662a255ea4a76d829d2ee640179f0211890d','[\"*\"]','2026-10-22 13:13:44',NULL,'2026-10-22 13:13:41','2026-10-22 13:13:44'),
(65,'App\\Models\\User',25,'auth_token','7429b652c61c5edfbed62feef1dda22e8c9cbac78787ab9db20e2c99f5a2f114','[\"*\"]','2026-10-22 13:16:07',NULL,'2026-10-22 13:16:03','2026-10-22 13:16:07'),
(66,'App\\Models\\User',25,'auth_token','4313e2cd0c14261bd6f3ea9bfdae5d0f5c987fd53a2318aaf760057a393f3238','[\"*\"]','2026-10-22 13:16:47',NULL,'2026-10-22 13:16:43','2026-10-22 13:16:47'),
(67,'App\\Models\\User',25,'auth_token','1483d08c66d5ddafe95d3a1c819b2475ff282620c8f71d90fac75a29260c2e11','[\"*\"]','2026-10-22 13:17:27',NULL,'2026-10-22 13:17:24','2026-10-22 13:17:27'),
(68,'App\\Models\\User',25,'auth_token','87072fb1ae7492d608e6a3ee6cb9036cfbb0612352cf26e76eceebc93e7edb2f','[\"*\"]','2026-10-22 13:19:54',NULL,'2026-10-22 13:19:50','2026-10-22 13:19:54'),
(69,'App\\Models\\User',25,'auth_token','b1f195374db28d037e0ffb86fba95fa266213149a824441a3b7c7d538ff81fa8','[\"*\"]','2026-10-22 13:21:35',NULL,'2026-10-22 13:21:32','2026-10-22 13:21:35'),
(70,'App\\Models\\User',25,'auth_token','331ee30bb1b34f0e175139caa77c402c9a69fe042130f7e1cf2e4e660de026b6','[\"*\"]','2026-10-22 13:31:58',NULL,'2026-10-22 13:31:35','2026-10-22 13:31:58'),
(71,'App\\Models\\User',25,'auth_token','7ccb20289fc236788faf60a3ca602ab3a57a1b6dfd64f13e81e8966bcacd1d9a','[\"*\"]','2026-10-22 13:32:27',NULL,'2026-10-22 13:32:02','2026-10-22 13:32:27'),
(72,'App\\Models\\User',25,'auth_token','59f891cd31fc22297258d87fa0acd33c14214f9f4e6b80e6b17aacf32bff587d','[\"*\"]','2026-10-22 13:34:35',NULL,'2026-10-22 13:34:13','2026-10-22 13:34:35'),
(73,'App\\Models\\User',25,'auth_token','7d18f1e3a884270b7e90d4d0804d3daa7389f5c690356fcdb33c8dcc3f02618e','[\"*\"]','2026-10-22 13:35:13',NULL,'2026-10-22 13:34:38','2026-10-22 13:35:13'),
(74,'App\\Models\\User',25,'auth_token','d0ce9b683e2bb5672074f09c4790013dec3300e197a193811b4ce3a8a4725d8d','[\"*\"]','2026-10-23 09:59:41',NULL,'2026-10-23 09:59:07','2026-10-23 09:59:41'),
(75,'App\\Models\\User',25,'auth_token','acf43f91880ba0bd857257bf33d86b82c8f407e24614859cdc53973f19ef13c9','[\"*\"]','2026-10-23 10:00:23',NULL,'2026-10-23 09:59:45','2026-10-23 10:00:23'),
(76,'App\\Models\\User',25,'auth_token','6ef87f26bfd3466bd0236175c63cdec123696c6ee12e236f4d5ace6b64aebd75','[\"*\"]','2026-10-23 10:07:18',NULL,'2026-10-23 10:06:40','2026-10-23 10:07:18'),
(77,'App\\Models\\User',25,'auth_token','d6aa532ba2280e555c9033ccda2f2cf61f0e73f167818f241fa1a235988c5f19','[\"*\"]','2026-10-23 10:08:06',NULL,'2026-10-23 10:07:24','2026-10-23 10:08:06'),
(78,'App\\Models\\User',25,'auth_token','80d81d8ac65a208ba387162752fbaf29f740c6638c40ea802867430a32c5f516','[\"*\"]','2026-10-24 08:38:25',NULL,'2026-10-24 08:37:44','2026-10-24 08:38:25'),
(79,'App\\Models\\User',25,'auth_token','ab827e040ff441af66615b314ce4dfeecf811186070513ca15195a9ba38b0863','[\"*\"]','2026-10-24 08:39:00',NULL,'2026-10-24 08:38:29','2026-10-24 08:39:00'),
(80,'App\\Models\\User',25,'auth_token','c895db1657a4768e9e842cb4c3d04d8858214a347e903249c51cd8e07171191c','[\"*\"]','2026-10-24 09:25:52',NULL,'2026-10-24 09:25:16','2026-10-24 09:25:52'),
(81,'App\\Models\\User',25,'auth_token','37b96e2dfe06b60d8adc905e4e9304cd9977f613d47e040aaa02a169cd5c63d1','[\"*\"]','2026-10-24 09:26:31',NULL,'2026-10-24 09:25:57','2026-10-24 09:26:31'),
(82,'App\\Models\\User',26,'auth_token','babff7d4b2bcd803685463f5ecb79644c2328394d857ff47956a073ce252558d','[\"*\"]','2026-10-25 09:42:35',NULL,'2026-10-25 09:42:21','2026-10-25 09:42:35'),
(84,'App\\Models\\User',26,'auth_token','da3c22c6d27587664b292c6001eb390dfa31d6daefc7b2708f55a49c24a57f1e','[\"*\"]','2026-10-25 09:44:09',NULL,'2026-10-25 09:43:52','2026-10-25 09:44:09'),
(86,'App\\Models\\User',26,'auth_token','7cd07b330c805b662af4f932f9ea30c28d837bf109a345840cbbe9ce292874a4','[\"*\"]','2026-10-25 09:45:52',NULL,'2026-10-25 09:45:14','2026-10-25 09:45:52'),
(88,'App\\Models\\User',26,'auth_token','8e09e757b1a374c5b4d19fa3440e337760e2cf1e5df752fc809e272921f54341','[\"*\"]','2026-10-25 09:47:37',NULL,'2026-10-25 09:47:03','2026-10-25 09:47:37'),
(89,'App\\Models\\User',3,'auth_token','ec8299ae7e837142095872fef7e1b1892760bb532f7a1087d695a06a0feff8ef','[\"*\"]','2026-10-25 09:47:41',NULL,'2026-10-25 09:47:39','2026-10-25 09:47:41'),
(91,'App\\Models\\User',26,'auth_token','d33c3dd334f6d05beea311919c99d09610d85e9fbe179fdbe523972393245a06','[\"*\"]','2026-10-25 09:49:33',NULL,'2026-10-25 09:49:00','2026-10-25 09:49:33'),
(92,'App\\Models\\User',3,'auth_token','938b9abffb20f60c92261af9216538a56a9d2455289e384d90f60ce1bef5d1d7','[\"*\"]','2026-10-25 09:49:38',NULL,'2026-10-25 09:49:36','2026-10-25 09:49:38'),
(93,'App\\Models\\User',26,'auth_token','bf512ccc7d93c7c7d4234a7fe1fc06e172d1cb50ededb87758ae8ddae1e5acf2','[\"*\"]','2026-10-26 16:36:24',NULL,'2026-10-25 09:57:42','2026-10-26 16:36:24'),
(94,'App\\Models\\User',26,'auth_token','ff91efb011f1ae1dc11c0929014f893573ecb50d954723a93a41b109c1a07c12','[\"*\"]','2026-10-25 10:27:12',NULL,'2026-10-25 10:27:01','2026-10-25 10:27:12'),
(95,'App\\Models\\User',26,'auth_token','2ede95bc9dad9ca7f22edf2cd0bdf11b8dd4f706d71c432286304b8592f1d0da','[\"*\"]','2026-10-25 10:29:49',NULL,'2026-10-25 10:29:36','2026-10-25 10:29:49'),
(96,'App\\Models\\User',26,'auth_token','6fa780c6febc99e3050da6538283e8e52e073205154ba04656ae3d974d525ae9','[\"*\"]','2026-10-25 10:30:59',NULL,'2026-10-25 10:30:51','2026-10-25 10:30:59'),
(98,'App\\Models\\User',26,'auth_token','8d4b29e3c339bc395539a2a0ca60c7479b9c8f76a10ec4141299ca2acd87d287','[\"*\"]','2026-10-25 10:32:59',NULL,'2026-10-25 10:32:22','2026-10-25 10:32:59'),
(99,'App\\Models\\User',3,'auth_token','27df23d13b8496b6e0afc25537a8d74f2f1f97da35696e8281178883559999aa','[\"*\"]','2026-10-25 10:33:03',NULL,'2026-10-25 10:33:01','2026-10-25 10:33:03'),
(100,'App\\Models\\User',25,'auth_token','6c8fba0ba2dd5dbbdad4602cc822c0ef978f9c00915cadcccb813860d43cdd1e','[\"*\"]','2026-10-30 10:44:20',NULL,'2026-10-30 10:44:14','2026-10-30 10:44:20'),
(101,'App\\Models\\User',25,'auth_token','98f206468dcc01c5cf147cd07a04496ed43100b7be7f96c999c586ce34e50d70','[\"*\"]','2026-10-30 10:46:12',NULL,'2026-10-30 10:46:05','2026-10-30 10:46:12'),
(102,'App\\Models\\User',25,'auth_token','76943aa5ba2d81c2aaa0d7f53030b5ab32214e9ca51e6474081ddf00e6c1b314','[\"*\"]',NULL,NULL,'2026-10-30 10:46:37','2026-10-30 10:46:37'),
(103,'App\\Models\\User',25,'auth_token','c833ddfb9960eeddef7ca55b3b30d1805dc22a650ffe4c8e83189c828f72b075','[\"*\"]','2026-10-30 10:49:07',NULL,'2026-10-30 10:47:51','2026-10-30 10:49:07'),
(105,'App\\Models\\User',25,'auth_token','ca7687082552e48ca546a9b9ea25a66884290788dd3ae31376bdab2a969c6857','[\"*\"]','2026-10-31 10:10:03',NULL,'2026-10-31 10:09:29','2026-10-31 10:10:03'),
(107,'App\\Models\\User',25,'auth_token','9c5b2c4dc051d4871ffe5be72a14bbaa656ea0f783cc125c8a39493b836c4794','[\"*\"]','2026-10-31 10:16:21',NULL,'2026-10-31 10:15:50','2026-10-31 10:16:21'),
(108,'App\\Models\\User',26,'auth_token','1ad1f3eecf7b1eee584c7c66b725efb39921664999fcf5ac7e682e16640fb57e','[\"*\"]','2026-11-01 10:19:17',NULL,'2026-11-01 10:19:14','2026-11-01 10:19:17'),
(109,'App\\Models\\User',26,'auth_token','13c7468411018e8ff7733e7cff009681aca49d44a3282b302ab2eb2108c06347','[\"*\"]','2026-11-01 10:20:04',NULL,'2026-11-01 10:19:48','2026-11-01 10:20:04'),
(110,'App\\Models\\User',27,'auth_token','aad2f2236b5bcac51781fd59a9bad57bb8b6077ccfd30de64336a183c1b72633','[\"*\"]','2026-11-01 10:20:15',NULL,'2026-11-01 10:20:08','2026-11-01 10:20:15'),
(111,'App\\Models\\User',25,'auth_token','d0fc16a0a233301531a79dd8823e5464cf6168b1cf8f0472550902b02942f92d','[\"*\"]','2026-11-04 08:58:57',NULL,'2026-11-04 08:57:37','2026-11-04 08:58:57'),
(112,'App\\Models\\User',25,'auth_token','358d026689a316533c0385cfb4ad8f6f9a77462d8bb2607b92f8faf0ecae28ca','[\"*\"]','2026-11-04 08:59:01',NULL,'2026-11-04 08:59:00','2026-11-04 08:59:01'),
(113,'App\\Models\\User',6,'auth_token','dc9c8356113336b85aab8f0b9e07ba8c38c5e2d5557bfe7d34998afefecba907','[\"*\"]','2026-11-04 08:59:10',NULL,'2026-11-04 08:59:05','2026-11-04 08:59:10'),
(114,'App\\Models\\User',1,'auth_token','627eb7685a4d31a18813974260c31ae4554abd93c508dad097c411d41a766173','[\"*\"]','2026-11-04 08:59:22',NULL,'2026-11-04 08:59:14','2026-11-04 08:59:22'),
(115,'App\\Models\\User',25,'auth_token','9f741b8a86a923fa3e57ceef28a9e2d8c13294763c9d2469cbcd7a2cc4ce1289','[\"*\"]','2026-11-04 09:11:07',NULL,'2026-11-04 09:10:59','2026-11-04 09:11:07'),
(118,'App\\Models\\User',26,'auth_token','4ee4a723c6afdb4a2ce01897637c58f517b79fb692edf0da271b77ef9412d0a2','[\"*\"]','2026-11-16 19:42:21',NULL,'2026-11-16 19:27:22','2026-11-16 19:42:21'),
(119,'App\\Models\\User',26,'auth_token','f714b0377c334c49310f85feee5452e2f07d9ecb968592ae856d0f2ad22717f4','[\"*\"]',NULL,NULL,'2026-11-16 20:06:00','2026-11-16 20:06:00'),
(120,'App\\Models\\User',26,'auth_token','522d984ff22322231f5655b78f1f6aa56a3eae71706e80fca86a6148039dce75','[\"*\"]',NULL,NULL,'2026-11-16 20:19:39','2026-11-16 20:19:39'),
(121,'App\\Models\\User',26,'auth_token','5c8737dfd86ec7366cb36dcb4524c7eef7dd5d24307321607ae16da1fb70dccd','[\"*\"]','2026-11-16 21:33:19',NULL,'2026-11-16 20:31:08','2026-11-16 21:33:19'),
(122,'App\\Models\\User',26,'auth_token','c2cfd4e71bd8d4a9f65611d0a2e71b43a24da3d56d10cb267d1ec6c25f9406dc','[\"*\"]','2026-11-16 21:31:51',NULL,'2026-11-16 21:30:24','2026-11-16 21:31:51'),
(123,'App\\Models\\User',25,'auth_token','fb111bd04a36b71c5b289d9f42b79da34366f64d10cd9d6e0581bc93e5bf2c0b','[\"*\"]','2026-11-18 22:02:39',NULL,'2026-11-18 22:02:24','2026-11-18 22:02:39'),
(124,'App\\Models\\User',25,'auth_token','ff78ab7c197e8e29fab068237d9e6a074e72d62c4e2fd099736b83aa40e151b7','[\"*\"]',NULL,NULL,'2026-11-21 09:02:45','2026-11-21 09:02:45'),
(125,'App\\Models\\User',25,'auth_token','3a46134c96089bcd194604c52508e3342907a47c27da8e4477f96a99ebe8862a','[\"*\"]','2026-11-21 09:16:19',NULL,'2026-11-21 09:16:15','2026-11-21 09:16:19'),
(126,'App\\Models\\User',25,'auth_token','e5217b86fbdd1e92fd8fb36bfc1e92ef36e6e589192663da8ba9e89db374c941','[\"*\"]','2026-11-21 09:18:38',NULL,'2026-11-21 09:18:27','2026-11-21 09:18:38');
/*!40000 ALTER TABLE `personal_access_tokens` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `progress`
--

DROP TABLE IF EXISTS `progress`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `progress` (
  `id` bigint(20) unsigned NOT NULL AUTO_INCREMENT,
  `user_id` bigint(20) unsigned NOT NULL,
  `current_level_id` bigint(20) unsigned DEFAULT NULL,
  `xp` int(11) NOT NULL DEFAULT 0,
  `completed_lessons` int(11) NOT NULL DEFAULT 0,
  `completed_challenges` int(11) NOT NULL DEFAULT 0,
  `created_at` timestamp NULL DEFAULT NULL,
  `updated_at` timestamp NULL DEFAULT NULL,
  `completed_lesson_ids` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_bin DEFAULT NULL CHECK (json_valid(`completed_lesson_ids`)),
  `completed_level_ids` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_bin DEFAULT NULL CHECK (json_valid(`completed_level_ids`)),
  `journey_completed` tinyint(1) NOT NULL DEFAULT 0,
  `journey_completed_at` timestamp NULL DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `progress_user_id_foreign` (`user_id`),
  KEY `progress_current_level_id_foreign` (`current_level_id`),
  CONSTRAINT `progress_current_level_id_foreign` FOREIGN KEY (`current_level_id`) REFERENCES `levels` (`id`) ON DELETE SET NULL,
  CONSTRAINT `progress_user_id_foreign` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB AUTO_INCREMENT=25 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `progress`
--

LOCK TABLES `progress` WRITE;
/*!40000 ALTER TABLE `progress` DISABLE KEYS */;
INSERT INTO `progress` VALUES
(1,3,1,350,0,2,'2026-10-11 12:47:08','2026-11-04 08:59:21',NULL,'[]',0,NULL),
(2,4,1,0,0,0,'2026-09-10 08:29:26','2026-11-04 08:59:21',NULL,'[]',0,NULL),
(3,5,2,350,2,2,'2026-10-11 12:47:08','2026-11-04 08:59:21','[\"30\",\"1\"]','[1]',0,NULL),
(4,6,13,750,0,5,'2026-10-11 12:47:08','2026-11-04 08:59:21',NULL,'[]',0,NULL),
(5,7,13,750,0,5,'2026-10-11 12:47:09','2026-11-04 08:59:21',NULL,'[]',0,NULL),
(12,15,1,380,0,2,'2026-10-11 12:47:06','2026-11-04 08:59:21',NULL,'[]',0,NULL),
(13,16,1,560,0,3,'2026-10-11 12:47:06','2026-11-04 08:59:21',NULL,'[]',0,NULL),
(14,17,1,290,0,1,'2026-10-11 12:47:06','2026-11-04 08:59:21',NULL,'[]',0,NULL),
(15,18,1,420,0,2,'2026-10-11 12:47:07','2026-11-04 08:59:21',NULL,'[]',0,NULL),
(16,19,13,880,0,5,'2026-10-11 12:47:07','2026-11-04 08:59:21',NULL,'[]',0,NULL),
(17,20,13,960,0,6,'2026-10-11 12:47:07','2026-11-04 08:59:21',NULL,'[]',0,NULL),
(18,21,13,670,0,4,'2026-10-11 12:47:08','2026-11-04 08:59:21',NULL,'[]',0,NULL),
(19,22,13,810,0,4,'2026-10-11 12:47:08','2026-11-04 08:59:21',NULL,'[]',0,NULL),
(20,23,13,1240,0,8,'2026-10-11 12:47:08','2026-11-04 08:59:21',NULL,'[]',0,NULL),
(22,25,2,10,1,0,'2026-10-22 12:42:22','2026-11-04 08:59:21','[1]','[1]',0,NULL),
(23,26,12,110,11,0,NULL,'2026-12-02 18:58:20','[1,2,3,4,5,6,7,8,9,10,11]','[1,2,3,4,5,6,7,8,9,10,11]',0,NULL),
(24,27,1,0,0,0,'2026-11-01 10:20:08','2026-11-04 08:59:21',NULL,'[]',0,NULL);
/*!40000 ALTER TABLE `progress` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `project_blocks`
--

DROP TABLE IF EXISTS `project_blocks`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `project_blocks` (
  `id` bigint(20) unsigned NOT NULL AUTO_INCREMENT,
  `project_id` bigint(20) unsigned NOT NULL,
  `blocks_data` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_bin NOT NULL CHECK (json_valid(`blocks_data`)),
  `created_at` timestamp NULL DEFAULT NULL,
  `updated_at` timestamp NULL DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `project_blocks_project_id_foreign` (`project_id`),
  CONSTRAINT `project_blocks_project_id_foreign` FOREIGN KEY (`project_id`) REFERENCES `projects` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB AUTO_INCREMENT=33 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `project_blocks`
--

LOCK TABLES `project_blocks` WRITE;
/*!40000 ALTER TABLE `project_blocks` DISABLE KEYS */;
INSERT INTO `project_blocks` VALUES
(1,1,'{\"some\": \"data\"}','2026-10-06 07:15:54','2026-10-06 07:15:54'),
(2,2,'{\"blocks\":{\"languageVersion\":0,\"blocks\":[{\"type\":\"codekid_move\",\"id\":\"D!VR,D8O@ejEDPUswYwL\",\"x\":530,\"y\":-560}]},\"codekid_world\":{\"width\":6,\"height\":5,\"playerStart\":{\"x\":0,\"y\":0},\"playerStartDirection\":\"EAST\",\"target\":{\"x\":4,\"y\":4},\"obstacles\":[{\"x\":1,\"y\":0},{\"x\":2,\"y\":0},{\"x\":3,\"y\":1},{\"x\":4,\"y\":2},{\"x\":5,\"y\":3},{\"x\":5,\"y\":4},{\"x\":1,\"y\":1}]}}','2026-10-06 07:23:08','2026-10-06 08:01:28'),
(8,8,'{\"blocks\":{\"languageVersion\":0,\"blocks\":[{\"type\":\"codekid_move\",\"id\":\"fOIoHlPrObM:Ta=y8uq}\",\"x\":270,\"y\":90},{\"type\":\"codekid_move\",\"id\":\"2z`(Xq}amBbf_{(~.bqD\",\"x\":170,\"y\":130},{\"type\":\"codekid_move\",\"id\":\"P[$38at`ZHx0c5PEA]k0\",\"x\":70,\"y\":190}]},\"codekid_world\":{\"width\":6,\"height\":5,\"playerStart\":{\"x\":1,\"y\":1},\"playerStartDirection\":\"EAST\",\"target\":{\"x\":4,\"y\":1},\"obstacles\":[{\"x\":2,\"y\":0},{\"x\":2,\"y\":2},{\"x\":2,\"y\":3},{\"x\":3,\"y\":2}]},\"text_code\":\"move();\\nmove();\\nmove();\\n\",\"codingMode\":\"blocks\"}','2026-10-10 07:44:20','2026-10-10 07:58:39'),
(9,9,'{}','2026-10-10 08:14:03','2026-10-10 08:14:03'),
(10,10,'{}','2026-10-10 09:13:16','2026-10-10 09:13:16'),
(11,11,'{}','2026-10-11 08:29:43','2026-10-11 08:29:43'),
(12,12,'{}','2026-10-11 09:08:27','2026-10-11 09:08:27'),
(13,13,'{}','2026-10-13 06:43:37','2026-10-13 06:43:37'),
(14,14,'{}','2026-10-13 06:48:52','2026-10-13 06:48:52'),
(15,15,'{}','2026-10-13 06:49:20','2026-10-13 06:49:20'),
(16,16,'{}','2026-10-13 06:49:27','2026-10-13 06:49:27'),
(17,17,'{}','2026-10-13 06:49:59','2026-10-13 06:49:59'),
(18,18,'{\"blocks\":{\"languageVersion\":0,\"blocks\":[{\"type\":\"codekid_repeat\",\"id\":\"[t64H0W#2R5T2k3pFxaB\",\"x\":30,\"y\":-50,\"fields\":{\"TIMES\":3},\"inputs\":{\"DO\":{\"block\":{\"type\":\"codekid_move_object\",\"id\":\"bnr^E*22j:Voy8B!nS]0\",\"fields\":{\"OBJECT\":\"hero\",\"DX\":10,\"DY\":0}}}}}]},\"codekid_world\":{\"width\":400,\"height\":300,\"playerStart\":{\"x\":50,\"y\":50},\"playerStartDirection\":\"EAST\",\"target\":{\"x\":-1,\"y\":-1},\"obstacles\":[],\"objects\":[{\"id\":\"hero\",\"type\":\"character\",\"x\":50,\"y\":150,\"visible\":true}],\"stageBackground\":\"\"},\"text_code\":\"move(\'hero\', 50, 0);\\n\",\"codingMode\":\"blocks\"}','2026-10-13 06:50:57','2026-10-14 08:24:36'),
(19,19,'{\"codekid_world\":{\"width\":6,\"height\":5,\"playerStart\":{\"x\":1,\"y\":1},\"playerStartDirection\":\"EAST\",\"target\":{\"x\":4,\"y\":1},\"obstacles\":[{\"x\":2,\"y\":0},{\"x\":2,\"y\":2},{\"x\":2,\"y\":3},{\"x\":3,\"y\":2}]},\"text_code\":\"move();\\nmove();\\nmove();\\n\",\"codingMode\":\"blocks\"}','2026-10-14 08:25:01','2026-10-14 08:25:06'),
(20,20,'{}','2026-10-21 07:56:19','2026-10-21 07:56:19'),
(21,21,'{}','2026-10-21 07:56:19','2026-10-21 07:56:19'),
(22,22,'{\"codekid_world\":{\"width\":400,\"height\":300,\"playerStart\":{\"x\":50,\"y\":50},\"playerStartDirection\":\"EAST\",\"target\":{\"x\":-1,\"y\":-1},\"obstacles\":[],\"objects\":[{\"id\":\"hero\",\"type\":\"character\",\"x\":50,\"y\":150,\"visible\":true}],\"stageBackground\":\"\"},\"text_code\":\"// CodeKid Verified Payload TC-06\\nint score = 42;\\nmove(\'hero\', 30, 20);\\nshowScore(score);\\n\",\"codingMode\":\"text\"}','2026-10-22 13:32:04','2026-10-22 13:32:17'),
(23,23,'{\"codekid_world\":{\"width\":400,\"height\":300,\"playerStart\":{\"x\":50,\"y\":50},\"playerStartDirection\":\"EAST\",\"target\":{\"x\":-1,\"y\":-1},\"obstacles\":[],\"objects\":[{\"id\":\"hero\",\"type\":\"character\",\"x\":50,\"y\":150,\"visible\":true}],\"stageBackground\":\"\"},\"text_code\":\"// CodeKid Verified Payload TC-06\\nint score = 42;\\nmove(\'hero\', 30, 20);\\nshowScore(score);\\n\",\"codingMode\":\"text\"}','2026-10-22 13:34:40','2026-10-22 13:34:53'),
(24,24,'{\"blocks\":{\"languageVersion\":0,\"blocks\":[{\"type\":\"codekid_repeat\",\"id\":\"b/_uVkd~}tvB*E4XrGQ2\",\"x\":40,\"y\":40,\"fields\":{\"TIMES\":3},\"inputs\":{\"DO\":{\"block\":{\"type\":\"codekid_move_object\",\"id\":\"uKi9ahh/gL@J^qRfYWO.\",\"fields\":{\"OBJECT\":\"hero\",\"DX\":10,\"DY\":0}}}}}]},\"codekid_world\":{\"width\":400,\"height\":300,\"playerStart\":{\"x\":50,\"y\":50},\"playerStartDirection\":\"EAST\",\"target\":{\"x\":-1,\"y\":-1},\"obstacles\":[],\"objects\":[{\"id\":\"hero\",\"type\":\"character\",\"x\":50,\"y\":150,\"visible\":true}],\"stageBackground\":\"\"},\"text_code\":\"// CodeKid Verified Payload TC-06\\nint score = 42;\\nmove(\'hero\', 30, 20);\\nshowScore(score);\\n\",\"codingMode\":\"text\"}','2026-10-23 09:59:49','2026-10-23 10:00:10'),
(25,25,'{\"blocks\":{\"languageVersion\":0,\"blocks\":[{\"type\":\"codekid_repeat\",\"id\":\"xTx|?3EI{tA$n#w]X8d%\",\"x\":40,\"y\":40,\"fields\":{\"TIMES\":3},\"inputs\":{\"DO\":{\"block\":{\"type\":\"codekid_move_object\",\"id\":\"gbbIuG%r$(H,%DY$yn-`\",\"fields\":{\"OBJECT\":\"hero\",\"DX\":10,\"DY\":0}}}}}]},\"codekid_world\":{\"width\":400,\"height\":300,\"playerStart\":{\"x\":50,\"y\":50},\"playerStartDirection\":\"EAST\",\"target\":{\"x\":-1,\"y\":-1},\"obstacles\":[],\"objects\":[{\"id\":\"hero\",\"type\":\"character\",\"x\":50,\"y\":150,\"visible\":true}],\"stageBackground\":\"\"},\"text_code\":\"// CodeKid Verified Payload TC-06\\nint score = 42;\\nmove(\'hero\', 30, 20);\\nshowScore(score);\\n\",\"codingMode\":\"text\"}','2026-10-23 10:07:30','2026-10-23 10:07:50'),
(26,26,'{\"blocks\":{\"languageVersion\":0,\"blocks\":[{\"type\":\"codekid_repeat\",\"id\":\"a#Xj=lzkm/*Q=j0w~e`v\",\"x\":50,\"y\":50,\"fields\":{\"TIMES\":7},\"inputs\":{\"DO\":{\"block\":{\"type\":\"codekid_move_object\",\"id\":\"=aB5qM$w$Ns+XZ1qY(@*\",\"fields\":{\"OBJECT\":\"hero\",\"DX\":42,\"DY\":15}}}}}]},\"codekid_world\":{\"width\":400,\"height\":300,\"playerStart\":{\"x\":50,\"y\":50},\"playerStartDirection\":\"EAST\",\"target\":{\"x\":-1,\"y\":-1},\"obstacles\":[],\"objects\":[{\"id\":\"hero\",\"type\":\"character\",\"x\":50,\"y\":150,\"visible\":true}],\"stageBackground\":\"\"},\"text_code\":\"for (int i=0; i<1500; i++) {\\n  move(\'hero\', 1, 0);\\n}\\n\",\"codingMode\":\"blocks\"}','2026-10-24 08:38:32','2026-10-24 08:38:48'),
(27,27,'{\"blocks\":{\"languageVersion\":0,\"blocks\":[{\"type\":\"codekid_repeat\",\"id\":\"`2q11(f^1^biT)l({[.,\",\"x\":50,\"y\":50,\"fields\":{\"TIMES\":7},\"inputs\":{\"DO\":{\"block\":{\"type\":\"codekid_move_object\",\"id\":\"EHD6f]`v-yO#5C9O/Yhj\",\"fields\":{\"OBJECT\":\"hero\",\"DX\":42,\"DY\":15}}}}}]},\"codekid_world\":{\"width\":400,\"height\":300,\"playerStart\":{\"x\":50,\"y\":50},\"playerStartDirection\":\"EAST\",\"target\":{\"x\":-1,\"y\":-1},\"obstacles\":[],\"objects\":[{\"id\":\"hero\",\"type\":\"character\",\"x\":50,\"y\":150,\"visible\":true}],\"stageBackground\":\"\"},\"text_code\":\"for (int i=0; i<1500; i++) {\\n  move(\'hero\', 1, 0);\\n}\\n\",\"codingMode\":\"blocks\"}','2026-10-24 09:26:02','2026-10-24 09:26:17'),
(28,28,'{\"blocks\":{\"languageVersion\":0,\"blocks\":[{\"type\":\"codekid_repeat\",\"id\":\"7vYF.{7*{Ug@{,V$qw]A\",\"x\":50,\"y\":50,\"fields\":{\"TIMES\":7},\"inputs\":{\"DO\":{\"block\":{\"type\":\"codekid_move_object\",\"id\":\"X0T1IIN:)hQD[#+-v%.*\",\"fields\":{\"OBJECT\":\"hero\",\"DX\":42,\"DY\":15}}}}}]},\"codekid_world\":{\"width\":400,\"height\":300,\"playerStart\":{\"x\":50,\"y\":50},\"playerStartDirection\":\"EAST\",\"target\":{\"x\":-1,\"y\":-1},\"obstacles\":[],\"objects\":[{\"id\":\"hero\",\"type\":\"character\",\"x\":50,\"y\":150,\"visible\":true}],\"stageBackground\":\"\"},\"text_code\":\"for (int i=0; i<1500; i++) {\\n  move(\'hero\', 1, 0);\\n}\\n\",\"codingMode\":\"blocks\"}','2026-10-31 10:09:35','2026-10-31 10:09:51'),
(29,29,'{\"blocks\":{\"languageVersion\":0,\"blocks\":[{\"type\":\"codekid_repeat\",\"id\":\"xz$3h%ST6_gyTpu3^InZ\",\"x\":50,\"y\":50,\"fields\":{\"TIMES\":7},\"inputs\":{\"DO\":{\"block\":{\"type\":\"codekid_move_object\",\"id\":\"K#_A.0B|{~q2D[U9[.qr\",\"fields\":{\"OBJECT\":\"hero\",\"DX\":42,\"DY\":15}}}}}]},\"codekid_world\":{\"width\":400,\"height\":300,\"playerStart\":{\"x\":50,\"y\":50},\"playerStartDirection\":\"EAST\",\"target\":{\"x\":-1,\"y\":-1},\"obstacles\":[],\"objects\":[{\"id\":\"hero\",\"type\":\"character\",\"x\":50,\"y\":150,\"visible\":true}],\"stageBackground\":\"\"},\"text_code\":\"for (int i=0; i<1500; i++) {\\n  move(\'hero\', 1, 0);\\n}\\n\",\"codingMode\":\"blocks\"}','2026-10-31 10:15:58','2026-10-31 10:16:12'),
(30,30,'{}','2026-11-18 22:02:27','2026-11-18 22:02:27'),
(31,31,'{}','2026-11-21 09:16:20','2026-11-21 09:16:20'),
(32,32,'{}','2026-11-21 09:18:28','2026-11-21 09:18:28');
/*!40000 ALTER TABLE `project_blocks` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `projects`
--

DROP TABLE IF EXISTS `projects`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `projects` (
  `id` bigint(20) unsigned NOT NULL AUTO_INCREMENT,
  `user_id` bigint(20) unsigned NOT NULL,
  `title` varchar(255) NOT NULL,
  `project_type` varchar(255) NOT NULL DEFAULT 'blank',
  `description` text DEFAULT NULL,
  `is_public` tinyint(1) NOT NULL DEFAULT 0,
  `created_at` timestamp NULL DEFAULT NULL,
  `updated_at` timestamp NULL DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `projects_user_id_foreign` (`user_id`),
  CONSTRAINT `projects_user_id_foreign` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB AUTO_INCREMENT=33 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `projects`
--

LOCK TABLES `projects` WRITE;
/*!40000 ALTER TABLE `projects` DISABLE KEYS */;
INSERT INTO `projects` VALUES
(1,3,'Cyber Maze Escape','maze','A cyber-themed labyrinth with moving obstacles and key doors.',1,'2026-10-11 12:47:09','2026-10-11 12:47:09'),
(2,6,'Space Station Orbit Maze','maze','Navigate the zero-gravity orbital corridors to reach the docking bay.',1,'2026-10-11 12:47:09','2026-10-11 12:47:09'),
(3,16,'Desert Ruins Labyrinth','maze','Dodge sand traps and ancient stone blocks to find the golden idol.',1,'2026-10-11 12:47:09','2026-10-11 12:47:09'),
(4,5,'Merlin and the Secret Key','story','An interactive fantasy branching dialogue adventure with Merlin.',1,'2026-10-11 12:47:09','2026-10-11 12:47:09'),
(5,20,'Whispering Forest Quest','story','Choose your path through the enchanted woods and meet magical creatures.',1,'2026-10-11 12:47:09','2026-10-11 12:47:09'),
(6,19,'Mission to Mars: The Choice','story','Interactive sci-fi simulation making critical crew decisions.',1,'2026-10-11 12:47:09','2026-10-11 12:47:09'),
(7,3,'Geometric Mandalas','drawing','Algorithmic geometric art using nested rotational loops.',1,'2026-10-11 12:47:09','2026-10-11 12:47:09'),
(8,6,'Neon Starburst Matrix','drawing','Multi-colored mathematical starburst generator with code.',1,'2026-10-11 12:47:09','2026-10-11 12:47:09'),
(9,16,'Pixel Art Rainbow Castle','drawing','Programmatic pen drawing creating vibrant rainbow fortress towers.',1,'2026-10-11 12:47:09','2026-10-11 12:47:09'),
(10,6,'Coin Catcher Mini-Game','free','A real visual mini-game with score variables and collision detection.',1,'2026-10-11 12:47:09','2026-10-11 12:47:09'),
(11,5,'Bouncing Star Sandbox','free','Physics simulation where sprites bounce off walls and react to clicks.',1,'2026-10-11 12:47:09','2026-10-11 12:47:09'),
(12,19,'Robo Dodge & Sprint','free','Fast-paced mini-game avoiding falling meteors with keyboard inputs.',1,'2026-10-11 12:47:09','2026-10-11 12:47:09'),
(13,5,'Maze Builder','maze','Design your own complex maze using blocks.',0,'2026-10-13 06:43:37','2026-10-13 06:43:37'),
(14,5,'Maze Builder','maze','Design your own complex maze using blocks.',0,'2026-10-13 06:48:52','2026-10-13 06:48:52'),
(15,5,'Maze Builder','maze','Design your own complex maze using blocks.',0,'2026-10-13 06:49:20','2026-10-13 06:49:20'),
(16,5,'Drawing App','draw','Program the character to draw shapes.',0,'2026-10-13 06:49:27','2026-10-13 06:49:27'),
(17,5,'Interactive Story','story','Create a path-based interactive adventure.',0,'2026-10-13 06:49:59','2026-10-13 06:49:59'),
(18,5,'Blank Canvas','free','Start completely from scratch.',0,'2026-10-13 06:50:57','2026-10-13 06:50:57'),
(19,5,'Maze Builder','maze','Design your own complex maze using blocks.',0,'2026-10-14 08:25:01','2026-10-14 08:25:01'),
(20,5,'Interactive Story','story','Create a path-based interactive adventure.',0,'2026-10-21 07:56:19','2026-10-21 07:56:19'),
(21,5,'Interactive Story','story','Create a path-based interactive adventure.',0,'2026-10-21 07:56:19','2026-10-21 07:56:19'),
(22,25,'Acceptance Blank Canvas','free','Test project',0,'2026-10-22 13:32:04','2026-10-22 13:32:04'),
(23,25,'Acceptance Blank Canvas','free','Test project',0,'2026-10-22 13:34:40','2026-10-22 13:34:40'),
(24,25,'Final Acceptance Blank Canvas','free','Blank canvas acceptance project',0,'2026-10-23 09:59:49','2026-10-23 09:59:49'),
(25,25,'Final Acceptance Blank Canvas','free','Blank canvas acceptance project',0,'2026-10-23 10:07:30','2026-10-23 10:07:30'),
(26,25,'Final Supervisor Acceptance Project','free','Blank canvas acceptance project',0,'2026-10-24 08:38:32','2026-10-24 08:38:32'),
(27,25,'Final Supervisor Acceptance Project','free','Blank canvas acceptance project',0,'2026-10-24 09:26:02','2026-10-24 09:26:02'),
(28,25,'Final Supervisor Acceptance Project','free','Blank canvas acceptance project',0,'2026-10-31 10:09:35','2026-10-31 10:09:35'),
(29,25,'Final Supervisor Acceptance Project','free','Blank canvas acceptance project',0,'2026-10-31 10:15:58','2026-10-31 10:15:58'),
(30,25,'TC-04 Verified Run Project','free','Blank canvas acceptance project for TC-04 verification',0,'2026-11-18 22:02:26','2026-11-18 22:02:26'),
(31,25,'TC-04 Verified Run Project','free','Blank canvas acceptance project for TC-04 verification',0,'2026-11-21 09:16:20','2026-11-21 09:16:20'),
(32,25,'TC-04 Verified Run Project','free','Blank canvas acceptance project for TC-04 verification',0,'2026-11-21 09:18:27','2026-11-21 09:18:27');
/*!40000 ALTER TABLE `projects` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `sessions`
--

DROP TABLE IF EXISTS `sessions`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `sessions` (
  `id` varchar(255) NOT NULL,
  `user_id` bigint(20) unsigned DEFAULT NULL,
  `ip_address` varchar(45) DEFAULT NULL,
  `user_agent` text DEFAULT NULL,
  `payload` longtext NOT NULL,
  `last_activity` int(11) NOT NULL,
  PRIMARY KEY (`id`),
  KEY `sessions_user_id_index` (`user_id`),
  KEY `sessions_last_activity_index` (`last_activity`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `sessions`
--

LOCK TABLES `sessions` WRITE;
/*!40000 ALTER TABLE `sessions` DISABLE KEYS */;
INSERT INTO `sessions` VALUES
('5VZ9upBoHuH6Kmkk7b4sfh5UdYBSelMsEM1c5bcr',NULL,'127.0.0.1','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/151.0.0.0 Safari/537.36 Edg/151.0.0.0','YTozOntzOjY6Il90b2tlbiI7czo0MDoiMWRFUnZuTXl3SVY1TndON3REaDF1dUpBSU5vMm13SHpiZzc1VzlESSI7czo5OiJfcHJldmlvdXMiO2E6Mjp7czozOiJ1cmwiO3M6MjE6Imh0dHA6Ly8xMjcuMC4wLjE6ODAwMCI7czo1OiJyb3V0ZSI7Tjt9czo2OiJfZmxhc2giO2E6Mjp7czozOiJvbGQiO2E6MDp7fXM6MzoibmV3IjthOjA6e319fQ==',1789556448),
('BR8DkxNNa8iQKn1NQPOXbWyqccTqM4Lf2Spwbn08',NULL,'127.0.0.1','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/153.0.0.0 Safari/537.36 Edg/153.0.0.0','YTozOntzOjY6Il90b2tlbiI7czo0MDoiY3FTdUZNbU1hOWxVQ3YycWxGNkNNdktISEVmT2JFN29zRFNaVllNUCI7czo5OiJfcHJldmlvdXMiO2E6Mjp7czozOiJ1cmwiO3M6MjE6Imh0dHA6Ly8xMjcuMC4wLjE6ODAwMCI7czo1OiJyb3V0ZSI7Tjt9czo2OiJfZmxhc2giO2E6Mjp7czozOiJvbGQiO2E6MDp7fXM6MzoibmV3IjthOjA6e319fQ==',1789907307),
('h2X9sPoB72kKn7NEeQd0TlFiaphkdNLP1fRlI40D',NULL,'127.0.0.1','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/151.0.0.0 Safari/537.36 Edg/151.0.0.0','YTozOntzOjY6Il90b2tlbiI7czo0MDoiOEtpRGJMUGN4QXZVc01hc2lZb2ViakRIdFJmQnFxaWM4ZEtsc0hlTyI7czo5OiJfcHJldmlvdXMiO2E6Mjp7czozOiJ1cmwiO3M6MjE6Imh0dHA6Ly8xMjcuMC4wLjE6ODAwMCI7czo1OiJyb3V0ZSI7Tjt9czo2OiJfZmxhc2giO2E6Mjp7czozOiJvbGQiO2E6MDp7fXM6MzoibmV3IjthOjA6e319fQ==',1789145498),
('KWYay0RVQi1tvijyehU7aAn11pur3zgmMH6cDWxL',NULL,'127.0.0.1','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/153.0.0.0 Safari/537.36 Edg/153.0.0.0','YTozOntzOjY6Il90b2tlbiI7czo0MDoibUIxSG9VR0R3ZnFocFZCZzdueFh3ODk2UTRkT282cjY2Tms3TFlkWiI7czo5OiJfcHJldmlvdXMiO2E6Mjp7czozOiJ1cmwiO3M6MjE6Imh0dHA6Ly8xMjcuMC4wLjE6ODAwMCI7czo1OiJyb3V0ZSI7Tjt9czo2OiJfZmxhc2giO2E6Mjp7czozOiJvbGQiO2E6MDp7fXM6MzoibmV3IjthOjA6e319fQ==',1790278580),
('XtMl9wILmiK5gvLhvqQ4gR69Zi4iCs6jAgY7hJm6',NULL,'127.0.0.1','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Code/1.116.0 Chrome/142.0.7444.265 Electron/39.8.7 Safari/537.36','YTozOntzOjY6Il90b2tlbiI7czo0MDoiOHlKakd5aGlqd3NSOHRtRmRteWJRZlJQT0xBdW5vY3g0SDlwYWd3TSI7czo5OiJfcHJldmlvdXMiO2E6Mjp7czozOiJ1cmwiO3M6MjE6Imh0dHA6Ly8xMjcuMC4wLjE6ODAwMCI7czo1OiJyb3V0ZSI7Tjt9czo2OiJfZmxhc2giO2E6Mjp7czozOiJvbGQiO2E6MDp7fXM6MzoibmV3IjthOjA6e319fQ==',1789664206),
('zQWqyCdnPcGJ5q9fMebK99acfzhQIEMfm0jmPV1n',NULL,'127.0.0.1','node','YToyOntzOjY6Il90b2tlbiI7czo0MDoiZGhWb0g4a3h6enV2OWNMR3M4NlpHbEtDY1RlT3hjaFU4S0lQUFJZNiI7czo2OiJfZmxhc2giO2E6Mjp7czozOiJvbGQiO2E6MDp7fXM6MzoibmV3IjthOjA6e319fQ==',1789037149);
/*!40000 ALTER TABLE `sessions` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `user_achievements`
--

DROP TABLE IF EXISTS `user_achievements`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `user_achievements` (
  `id` bigint(20) unsigned NOT NULL AUTO_INCREMENT,
  `user_id` bigint(20) unsigned NOT NULL,
  `achievement_id` bigint(20) unsigned NOT NULL,
  `created_at` timestamp NULL DEFAULT NULL,
  `updated_at` timestamp NULL DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `user_achievements_user_id_achievement_id_unique` (`user_id`,`achievement_id`),
  KEY `user_achievements_achievement_id_foreign` (`achievement_id`),
  CONSTRAINT `user_achievements_achievement_id_foreign` FOREIGN KEY (`achievement_id`) REFERENCES `achievements` (`id`) ON DELETE CASCADE,
  CONSTRAINT `user_achievements_user_id_foreign` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB AUTO_INCREMENT=98 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `user_achievements`
--

LOCK TABLES `user_achievements` WRITE;
/*!40000 ALTER TABLE `user_achievements` DISABLE KEYS */;
INSERT INTO `user_achievements` VALUES
(1,3,1,'2026-10-11 12:47:09','2026-10-11 12:47:09'),
(2,4,1,'2026-10-11 12:47:09','2026-10-11 12:47:09'),
(3,5,1,'2026-10-11 12:47:09','2026-10-11 12:47:09'),
(4,6,1,'2026-10-11 12:47:09','2026-10-11 12:47:09'),
(5,6,2,'2026-10-11 12:47:09','2026-10-11 12:47:09'),
(6,6,3,'2026-10-11 12:47:09','2026-10-11 12:47:09'),
(7,6,5,'2026-10-11 12:47:09','2026-10-11 12:47:09'),
(8,7,1,'2026-10-11 12:47:09','2026-10-11 12:47:09'),
(9,7,2,'2026-10-11 12:47:09','2026-10-11 12:47:09'),
(10,7,3,'2026-10-11 12:47:09','2026-10-11 12:47:09'),
(11,7,5,'2026-10-11 12:47:09','2026-10-11 12:47:09'),
(12,15,1,'2026-10-11 12:47:09','2026-10-11 12:47:09'),
(13,16,1,'2026-10-11 12:47:09','2026-10-11 12:47:09'),
(14,17,1,'2026-10-11 12:47:09','2026-10-11 12:47:09'),
(15,18,1,'2026-10-11 12:47:09','2026-10-11 12:47:09'),
(16,19,1,'2026-10-11 12:47:09','2026-10-11 12:47:09'),
(17,19,2,'2026-10-11 12:47:09','2026-10-11 12:47:09'),
(18,19,3,'2026-10-11 12:47:09','2026-10-11 12:47:09'),
(19,19,5,'2026-10-11 12:47:09','2026-10-11 12:47:09'),
(20,20,1,'2026-10-11 12:47:09','2026-10-11 12:47:09'),
(21,20,2,'2026-10-11 12:47:09','2026-10-11 12:47:09'),
(22,20,3,'2026-10-11 12:47:09','2026-10-11 12:47:09'),
(23,20,5,'2026-10-11 12:47:09','2026-10-11 12:47:09'),
(24,21,1,'2026-10-11 12:47:09','2026-10-11 12:47:09'),
(25,21,2,'2026-10-11 12:47:09','2026-10-11 12:47:09'),
(26,21,3,'2026-10-11 12:47:09','2026-10-11 12:47:09'),
(27,21,5,'2026-10-11 12:47:09','2026-10-11 12:47:09'),
(28,22,1,'2026-10-11 12:47:09','2026-10-11 12:47:09'),
(29,22,2,'2026-10-11 12:47:09','2026-10-11 12:47:09'),
(30,22,3,'2026-10-11 12:47:09','2026-10-11 12:47:09'),
(31,22,5,'2026-10-11 12:47:09','2026-10-11 12:47:09'),
(32,23,1,'2026-10-11 12:47:09','2026-10-11 12:47:09'),
(33,23,2,'2026-10-11 12:47:09','2026-10-11 12:47:09'),
(34,23,3,'2026-10-11 12:47:09','2026-10-11 12:47:09'),
(35,23,5,'2026-10-11 12:47:09','2026-10-11 12:47:09'),
(82,25,1,NULL,'2026-10-31 10:15:41'),
(97,26,1,'2026-12-02 18:58:22','2026-12-02 18:58:22');
/*!40000 ALTER TABLE `user_achievements` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `users`
--

DROP TABLE IF EXISTS `users`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `users` (
  `id` bigint(20) unsigned NOT NULL AUTO_INCREMENT,
  `name` varchar(255) NOT NULL,
  `email` varchar(255) NOT NULL,
  `email_verified_at` timestamp NULL DEFAULT NULL,
  `password` varchar(255) NOT NULL,
  `role` enum('student','teacher','admin') NOT NULL DEFAULT 'student',
  `age_group` varchar(20) DEFAULT NULL,
  `is_demo` tinyint(1) NOT NULL DEFAULT 0,
  `remember_token` varchar(100) DEFAULT NULL,
  `created_at` timestamp NULL DEFAULT NULL,
  `updated_at` timestamp NULL DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `users_email_unique` (`email`)
) ENGINE=InnoDB AUTO_INCREMENT=28 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `users`
--

LOCK TABLES `users` WRITE;
/*!40000 ALTER TABLE `users` DISABLE KEYS */;
INSERT INTO `users` VALUES
(1,'Admin User','admin@codekid.com','2026-09-09 19:32:09','$2y$12$XMrqA0ydNKy36oIJtRCSTOd/8P4jnaD97TNBA27MWi.Oh05R8TihC','admin','kid',0,'y9r5G2340f','2026-09-09 19:32:09','2026-10-13 06:45:27'),
(2,'Prof. Alan Vance','teacher@codekid.com','2026-09-09 19:32:10','$2y$12$ApcnANL1LYcSU4kQD3HfDe.TLyqfhiU1dvchIpkjOZVeQ0dGGj1bu','teacher','kid',0,'m5BEcAzC7Z','2026-09-09 19:32:10','2026-10-11 12:47:05'),
(3,'Alex Student','student@codekid.com','2026-09-09 19:32:10','$2y$12$V0qxxjkVeVVXiPWb6o26E.DsiKMV8mhbNj1J45CNSJGaqQMwu4lb2','student','kid',0,'JJT9odOyTo','2026-09-09 19:32:10','2026-10-11 12:47:05'),
(4,'mehdi','mehdi111@test.com',NULL,'$2y$12$5scgJwG5zj2zKstnnmr74.eplD0xGvvmj43bm0lF3z3h8Cn0W1Bj2','student','kid',0,NULL,'2026-09-10 08:29:26','2026-10-11 11:42:48'),
(5,'Mehdi Kid','mehdikid@test.com',NULL,'$2y$12$TV2PsZqpn/j7pxQWgnd1We8URcdn1puGDWKDXNaNTCwdlIyYg8A4u','student','kid',0,NULL,'2026-09-10 09:16:38','2026-10-11 12:47:05'),
(6,'Mehdi Teen','mehditeen@test.com',NULL,'$2y$12$CLPhxaD.xiCgx1iVcJNcROIsWuo2o/7QCa31PyjMk8A922ILFSFH.','student','teen',0,NULL,'2026-09-10 09:17:10','2026-11-04 08:59:05'),
(7,'Mehdi Teen','mehditeen@gmail.com',NULL,'$2y$12$PKTjKO5/etuvdjs1P8TSFOGyHMdz9LyqQKzuLAELZtpvtHVEzsucG','student','teen',0,NULL,'2026-10-06 07:06:48','2026-10-11 12:47:05'),
(14,'Sarah Jenkins','sarah.jenkins@codekid.com',NULL,'$2y$12$IzsCd3uz/mG1s7cyiCdBG.oMqz6/NaHgB7bu.eHpAOeB10BpOs7am','teacher','kid',0,NULL,'2026-10-11 12:47:05','2026-10-11 12:47:05'),
(15,'Leo Rossi','leo.rossi@codekid.com',NULL,'$2y$12$/gN9W1Al8aLCjlXEYjPdYeheXmfX1NPab3geOsfoCahvt0Cpakdca','student','kid',0,NULL,'2026-10-11 12:47:06','2026-10-11 12:47:06'),
(16,'Maya Chen','maya.chen@codekid.com',NULL,'$2y$12$9GttG0nvBnED7.YcPxQpcu5QtVNGAV1b.nRLiBG19eKN1HIoGprae','student','kid',0,NULL,'2026-10-11 12:47:06','2026-10-11 12:47:06'),
(17,'Yasmine Benali','yasmine.benali@codekid.com',NULL,'$2y$12$aJerem4g570pB6mwmsyc7OmUw/3uVwluWxJaJtmpVkOqOzT2kQ9AG','student','kid',0,NULL,'2026-10-11 12:47:06','2026-10-11 12:47:06'),
(18,'Adam Smith','adam.smith@codekid.com',NULL,'$2y$12$Fi97wyVPO.w40jpN4qhPRuvoyM9C80idaAGrXACr8qsuE5f.VjuxO','student','kid',0,NULL,'2026-10-11 12:47:07','2026-10-11 12:47:07'),
(19,'Zack Taylor','zack.taylor@codekid.com',NULL,'$2y$12$DqC46BABEAl.dS.K5Kh7G.XQAGkFNI2llf5mw4.WXfFhKTvj3FgB2','student','teen',0,NULL,'2026-10-11 12:47:07','2026-10-11 12:47:07'),
(20,'Layla Mansoor','layla.mansoor@codekid.com',NULL,'$2y$12$cM.v1l89d72NRsutS7cP/OFU24Bk2JHvMdXfAmGYvQFyFaHjBFMH2','student','teen',0,NULL,'2026-10-11 12:47:07','2026-10-11 12:47:07'),
(21,'Marcus Vance','marcus.vance@codekid.com',NULL,'$2y$12$OG8CbdOw0n78RKZ7l0QJ2.p3W/IH32D3FpG3wv/z1UfQuXCxr8yHe','student','teen',0,NULL,'2026-10-11 12:47:08','2026-10-11 12:47:08'),
(22,'Amina Idrissi','amina.idrissi@codekid.com',NULL,'$2y$12$3XZiT2rh/9.N8OYRhBY1kuEViLUT8T/xfaWP7wzfMK.IYEnjGUT7.','student','teen',0,NULL,'2026-10-11 12:47:08','2026-10-11 12:47:08'),
(23,'David Kim','david.kim@codekid.com',NULL,'$2y$12$y7veZHkGfUuUNLZQZh/dVOD/KC3HTbXTxUiwG2TavSgqEfd785mNu','student','teen',0,NULL,'2026-10-11 12:47:08','2026-10-11 12:47:08'),
(25,'Acceptance Student','test_acceptance_student@codekid.test',NULL,'$2y$12$.9UkvUVlr1mp0bXGVe6yN.qDLcAGZwFzswKjmHFhdsKLIvakkngZq','student','kid',0,NULL,'2026-10-22 12:42:22','2026-10-31 10:15:02'),
(26,'Demo Student','demo.kid@codekid.test',NULL,'$2y$12$yQPnSnx36kHWHb8Jlf2SIOPh7g2SZhhfNp3UiGOEIEOc5RNdk6vo.','student','kid',1,NULL,'2026-10-25 09:20:19','2026-12-02 18:58:20'),
(27,'Regular Incomplete Learner','regular.learner.1793532004994@codekid.test',NULL,'$2y$12$QqoaLHFWN5RqfGvzxltOPOwsFm5.tuiCmi2K0/YmjQ6Q3gTV8eJ9u','student','kid',0,NULL,'2026-11-01 10:20:08','2026-11-01 10:20:08');
/*!40000 ALTER TABLE `users` ENABLE KEYS */;
UNLOCK TABLES;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*M!100616 SET NOTE_VERBOSITY=@OLD_NOTE_VERBOSITY */;

-- Dump completed on 2026-12-02 20:58:23
