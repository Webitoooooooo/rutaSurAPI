/*M!999999\- enable the sandbox mode */ 

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

CREATE DATABASE /*!32312 IF NOT EXISTS*/ `rutasur` /*!40100 DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci */;

USE `rutasur`;
DROP TABLE IF EXISTS `auth_group`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `auth_group` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `name` varchar(150) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `name` (`name`)
) ENGINE=InnoDB AUTO_INCREMENT=4 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

LOCK TABLES `auth_group` WRITE;
/*!40000 ALTER TABLE `auth_group` DISABLE KEYS */;
INSERT INTO `auth_group` VALUES
(1,'Administrador'),
(3,'Cliente'),
(2,'Tecnico');
/*!40000 ALTER TABLE `auth_group` ENABLE KEYS */;
UNLOCK TABLES;
DROP TABLE IF EXISTS `auth_group_permissions`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `auth_group_permissions` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT,
  `group_id` int(11) NOT NULL,
  `permission_id` int(11) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_group_permissions_group_id_permission_id_0cd325b0_uniq` (`group_id`,`permission_id`),
  KEY `auth_group_permissio_permission_id_84c5c92e_fk_auth_perm` (`permission_id`),
  CONSTRAINT `auth_group_permissio_permission_id_84c5c92e_fk_auth_perm` FOREIGN KEY (`permission_id`) REFERENCES `auth_permission` (`id`),
  CONSTRAINT `auth_group_permissions_group_id_b120cbf9_fk_auth_group_id` FOREIGN KEY (`group_id`) REFERENCES `auth_group` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

LOCK TABLES `auth_group_permissions` WRITE;
/*!40000 ALTER TABLE `auth_group_permissions` DISABLE KEYS */;
/*!40000 ALTER TABLE `auth_group_permissions` ENABLE KEYS */;
UNLOCK TABLES;
DROP TABLE IF EXISTS `auth_permission`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `auth_permission` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `name` varchar(255) NOT NULL,
  `content_type_id` int(11) NOT NULL,
  `codename` varchar(100) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_permission_content_type_id_codename_01ab375a_uniq` (`content_type_id`,`codename`),
  CONSTRAINT `auth_permission_content_type_id_2f476e4b_fk_django_co` FOREIGN KEY (`content_type_id`) REFERENCES `django_content_type` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=41 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

LOCK TABLES `auth_permission` WRITE;
/*!40000 ALTER TABLE `auth_permission` DISABLE KEYS */;
INSERT INTO `auth_permission` VALUES
(1,'Can add log entry',1,'add_logentry'),
(2,'Can change log entry',1,'change_logentry'),
(3,'Can delete log entry',1,'delete_logentry'),
(4,'Can view log entry',1,'view_logentry'),
(5,'Can add permission',2,'add_permission'),
(6,'Can change permission',2,'change_permission'),
(7,'Can delete permission',2,'delete_permission'),
(8,'Can view permission',2,'view_permission'),
(9,'Can add group',3,'add_group'),
(10,'Can change group',3,'change_group'),
(11,'Can delete group',3,'delete_group'),
(12,'Can view group',3,'view_group'),
(13,'Can add user',4,'add_user'),
(14,'Can change user',4,'change_user'),
(15,'Can delete user',4,'delete_user'),
(16,'Can view user',4,'view_user'),
(17,'Can add content type',5,'add_contenttype'),
(18,'Can change content type',5,'change_contenttype'),
(19,'Can delete content type',5,'delete_contenttype'),
(20,'Can view content type',5,'view_contenttype'),
(21,'Can add session',6,'add_session'),
(22,'Can change session',6,'change_session'),
(23,'Can delete session',6,'delete_session'),
(24,'Can view session',6,'view_session'),
(25,'Can add categoria servicio',7,'add_categoriaservicio'),
(26,'Can change categoria servicio',7,'change_categoriaservicio'),
(27,'Can delete categoria servicio',7,'delete_categoriaservicio'),
(28,'Can view categoria servicio',7,'view_categoriaservicio'),
(29,'Can add cliente',8,'add_cliente'),
(30,'Can change cliente',8,'change_cliente'),
(31,'Can delete cliente',8,'delete_cliente'),
(32,'Can view cliente',8,'view_cliente'),
(33,'Can add vehiculo',9,'add_vehiculo'),
(34,'Can change vehiculo',9,'change_vehiculo'),
(35,'Can delete vehiculo',9,'delete_vehiculo'),
(36,'Can view vehiculo',9,'view_vehiculo'),
(37,'Can add orden trabajo',10,'add_ordentrabajo'),
(38,'Can change orden trabajo',10,'change_ordentrabajo'),
(39,'Can delete orden trabajo',10,'delete_ordentrabajo'),
(40,'Can view orden trabajo',10,'view_ordentrabajo');
/*!40000 ALTER TABLE `auth_permission` ENABLE KEYS */;
UNLOCK TABLES;
DROP TABLE IF EXISTS `auth_user`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `auth_user` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `password` varchar(128) NOT NULL,
  `last_login` datetime(6) DEFAULT NULL,
  `is_superuser` tinyint(1) NOT NULL,
  `username` varchar(150) NOT NULL,
  `first_name` varchar(150) NOT NULL,
  `last_name` varchar(150) NOT NULL,
  `email` varchar(254) NOT NULL,
  `is_staff` tinyint(1) NOT NULL,
  `is_active` tinyint(1) NOT NULL,
  `date_joined` datetime(6) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `username` (`username`)
) ENGINE=InnoDB AUTO_INCREMENT=4 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

LOCK TABLES `auth_user` WRITE;
/*!40000 ALTER TABLE `auth_user` DISABLE KEYS */;
INSERT INTO `auth_user` VALUES
(1,'pbkdf2_sha256$1000000$oBHWXeDvidMSWc6pJC0LOZ$v2c+1N+9YXYahTb96EhJvrOntzleO96f34uRT3sRGME=',NULL,0,'admin_rutasur','','','admin@rutasur.cl',1,1,'2026-12-17 18:03:53.862784'),
(2,'pbkdf2_sha256$1000000$fas6I4OTI13FXa108CrQ5E$4FxkRWvgsNeZ2ymGbXQ55LNf4bn0MEU9dBb2fIK2QHs=',NULL,0,'tecnico_juan','','','juan.tecnico@rutasur.cl',0,1,'2026-12-17 18:03:54.280289'),
(3,'pbkdf2_sha256$1000000$GIf56pI8Hz9b7pWcEYtrgq$bwN1Pz26RCOYW+viY2GtBeHjahMscnBW/3QqMcOwbQY=',NULL,0,'cliente_camila','','','camila.rojas@ejemplo.cl',0,1,'2026-12-17 18:03:54.688367');
/*!40000 ALTER TABLE `auth_user` ENABLE KEYS */;
UNLOCK TABLES;
DROP TABLE IF EXISTS `auth_user_groups`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `auth_user_groups` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT,
  `user_id` int(11) NOT NULL,
  `group_id` int(11) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_user_groups_user_id_group_id_94350c0c_uniq` (`user_id`,`group_id`),
  KEY `auth_user_groups_group_id_97559544_fk_auth_group_id` (`group_id`),
  CONSTRAINT `auth_user_groups_group_id_97559544_fk_auth_group_id` FOREIGN KEY (`group_id`) REFERENCES `auth_group` (`id`),
  CONSTRAINT `auth_user_groups_user_id_6a12ed8b_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=4 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

LOCK TABLES `auth_user_groups` WRITE;
/*!40000 ALTER TABLE `auth_user_groups` DISABLE KEYS */;
INSERT INTO `auth_user_groups` VALUES
(1,1,1),
(2,2,2),
(3,3,3);
/*!40000 ALTER TABLE `auth_user_groups` ENABLE KEYS */;
UNLOCK TABLES;
DROP TABLE IF EXISTS `auth_user_user_permissions`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `auth_user_user_permissions` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT,
  `user_id` int(11) NOT NULL,
  `permission_id` int(11) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_user_user_permissions_user_id_permission_id_14a6b632_uniq` (`user_id`,`permission_id`),
  KEY `auth_user_user_permi_permission_id_1fbb5f2c_fk_auth_perm` (`permission_id`),
  CONSTRAINT `auth_user_user_permi_permission_id_1fbb5f2c_fk_auth_perm` FOREIGN KEY (`permission_id`) REFERENCES `auth_permission` (`id`),
  CONSTRAINT `auth_user_user_permissions_user_id_a95ead1b_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

LOCK TABLES `auth_user_user_permissions` WRITE;
/*!40000 ALTER TABLE `auth_user_user_permissions` DISABLE KEYS */;
/*!40000 ALTER TABLE `auth_user_user_permissions` ENABLE KEYS */;
UNLOCK TABLES;
DROP TABLE IF EXISTS `django_admin_log`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `django_admin_log` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `action_time` datetime(6) NOT NULL,
  `object_id` longtext DEFAULT NULL,
  `object_repr` varchar(200) NOT NULL,
  `action_flag` smallint(5) unsigned NOT NULL CHECK (`action_flag` >= 0),
  `change_message` longtext NOT NULL,
  `content_type_id` int(11) DEFAULT NULL,
  `user_id` int(11) NOT NULL,
  PRIMARY KEY (`id`),
  KEY `django_admin_log_content_type_id_c4bce8eb_fk_django_co` (`content_type_id`),
  KEY `django_admin_log_user_id_c564eba6_fk_auth_user_id` (`user_id`),
  CONSTRAINT `django_admin_log_content_type_id_c4bce8eb_fk_django_co` FOREIGN KEY (`content_type_id`) REFERENCES `django_content_type` (`id`),
  CONSTRAINT `django_admin_log_user_id_c564eba6_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

LOCK TABLES `django_admin_log` WRITE;
/*!40000 ALTER TABLE `django_admin_log` DISABLE KEYS */;
/*!40000 ALTER TABLE `django_admin_log` ENABLE KEYS */;
UNLOCK TABLES;
DROP TABLE IF EXISTS `django_content_type`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `django_content_type` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `app_label` varchar(100) NOT NULL,
  `model` varchar(100) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `django_content_type_app_label_model_76bd3d3b_uniq` (`app_label`,`model`)
) ENGINE=InnoDB AUTO_INCREMENT=11 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

LOCK TABLES `django_content_type` WRITE;
/*!40000 ALTER TABLE `django_content_type` DISABLE KEYS */;
INSERT INTO `django_content_type` VALUES
(1,'admin','logentry'),
(3,'auth','group'),
(2,'auth','permission'),
(4,'auth','user'),
(5,'contenttypes','contenttype'),
(6,'sessions','session'),
(7,'taller','categoriaservicio'),
(8,'taller','cliente'),
(10,'taller','ordentrabajo'),
(9,'taller','vehiculo');
/*!40000 ALTER TABLE `django_content_type` ENABLE KEYS */;
UNLOCK TABLES;
DROP TABLE IF EXISTS `django_migrations`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `django_migrations` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT,
  `app` varchar(255) NOT NULL,
  `name` varchar(255) NOT NULL,
  `applied` datetime(6) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=20 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

LOCK TABLES `django_migrations` WRITE;
/*!40000 ALTER TABLE `django_migrations` DISABLE KEYS */;
INSERT INTO `django_migrations` VALUES
(1,'contenttypes','0001_initial','2026-12-17 18:03:52.876799'),
(2,'auth','0001_initial','2026-12-17 18:03:52.933039'),
(3,'admin','0001_initial','2026-12-17 18:03:52.947968'),
(4,'admin','0002_logentry_remove_auto_add','2026-12-17 18:03:52.954427'),
(5,'admin','0003_logentry_add_action_flag_choices','2026-12-17 18:03:52.961042'),
(6,'contenttypes','0002_remove_content_type_name','2026-12-17 18:03:52.984048'),
(7,'auth','0002_alter_permission_name_max_length','2026-12-17 18:03:52.998665'),
(8,'auth','0003_alter_user_email_max_length','2026-12-17 18:03:53.010861'),
(9,'auth','0004_alter_user_username_opts','2026-12-17 18:03:53.017341'),
(10,'auth','0005_alter_user_last_login_null','2026-12-17 18:03:53.029240'),
(11,'auth','0006_require_contenttypes_0002','2026-12-17 18:03:53.030080'),
(12,'auth','0007_alter_validators_add_error_messages','2026-12-17 18:03:53.036097'),
(13,'auth','0008_alter_user_username_max_length','2026-12-17 18:03:53.045417'),
(14,'auth','0009_alter_user_last_name_max_length','2026-12-17 18:03:53.053393'),
(15,'auth','0010_alter_group_name_max_length','2026-12-17 18:03:53.060914'),
(16,'auth','0011_update_proxy_permissions','2026-12-17 18:03:53.066923'),
(17,'auth','0012_alter_user_first_name_max_length','2026-12-17 18:03:53.073432'),
(18,'sessions','0001_initial','2026-12-17 18:03:53.081069'),
(19,'taller','0001_initial','2026-12-17 18:03:53.109449');
/*!40000 ALTER TABLE `django_migrations` ENABLE KEYS */;
UNLOCK TABLES;
DROP TABLE IF EXISTS `django_session`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `django_session` (
  `session_key` varchar(40) NOT NULL,
  `session_data` longtext NOT NULL,
  `expire_date` datetime(6) NOT NULL,
  PRIMARY KEY (`session_key`),
  KEY `django_session_expire_date_a5c62663` (`expire_date`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

LOCK TABLES `django_session` WRITE;
/*!40000 ALTER TABLE `django_session` DISABLE KEYS */;
/*!40000 ALTER TABLE `django_session` ENABLE KEYS */;
UNLOCK TABLES;
DROP TABLE IF EXISTS `taller_categoriaservicio`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `taller_categoriaservicio` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT,
  `nombre` varchar(100) NOT NULL,
  `descripcion` longtext NOT NULL,
  `activa` tinyint(1) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `nombre` (`nombre`)
) ENGINE=InnoDB AUTO_INCREMENT=4 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

LOCK TABLES `taller_categoriaservicio` WRITE;
/*!40000 ALTER TABLE `taller_categoriaservicio` DISABLE KEYS */;
INSERT INTO `taller_categoriaservicio` VALUES
(1,'Mantención Preventiva','Cambio de aceite y filtros, revisión de niveles y componentes.',1),
(2,'Frenos','Revisión y cambio de pastillas, discos y líquido de frenos.',1),
(3,'Diagnóstico Electrónico','Lectura de códigos de falla con escáner OBD-II. Servicio suspendido.',0);
/*!40000 ALTER TABLE `taller_categoriaservicio` ENABLE KEYS */;
UNLOCK TABLES;
DROP TABLE IF EXISTS `taller_cliente`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `taller_cliente` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT,
  `rut` varchar(12) NOT NULL,
  `nombre` varchar(100) NOT NULL,
  `correo` varchar(254) NOT NULL,
  `telefono` varchar(20) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `rut` (`rut`),
  UNIQUE KEY `correo` (`correo`)
) ENGINE=InnoDB AUTO_INCREMENT=4 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

LOCK TABLES `taller_cliente` WRITE;
/*!40000 ALTER TABLE `taller_cliente` DISABLE KEYS */;
INSERT INTO `taller_cliente` VALUES
(1,'12345678-5','Camila Rojas Muñoz','camila.rojas@ejemplo.cl','+56 9 8765 4321'),
(2,'76123456-0','Transportes del Maule SpA','contacto@transportesdelmaule.cl','+56 71 223 4455'),
(3,'18765432-7','Pedro Alarcón Silva','pedro.alarcon@ejemplo.cl','+56 9 1234 5678');
/*!40000 ALTER TABLE `taller_cliente` ENABLE KEYS */;
UNLOCK TABLES;
DROP TABLE IF EXISTS `taller_ordentrabajo`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `taller_ordentrabajo` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT,
  `folio` varchar(20) NOT NULL,
  `diagnostico` longtext NOT NULL,
  `costo_total` decimal(12,2) NOT NULL,
  `estado` varchar(20) NOT NULL,
  `fecha_creacion` datetime(6) NOT NULL,
  `categoria_id` bigint(20) NOT NULL,
  `vehiculo_id` bigint(20) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `folio` (`folio`),
  KEY `taller_ordentrabajo_categoria_id_f4c9f4b6_fk_taller_ca` (`categoria_id`),
  KEY `taller_ordentrabajo_vehiculo_id_4591ebaa_fk_taller_vehiculo_id` (`vehiculo_id`),
  CONSTRAINT `taller_ordentrabajo_categoria_id_f4c9f4b6_fk_taller_ca` FOREIGN KEY (`categoria_id`) REFERENCES `taller_categoriaservicio` (`id`),
  CONSTRAINT `taller_ordentrabajo_vehiculo_id_4591ebaa_fk_taller_vehiculo_id` FOREIGN KEY (`vehiculo_id`) REFERENCES `taller_vehiculo` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=7 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

LOCK TABLES `taller_ordentrabajo` WRITE;
/*!40000 ALTER TABLE `taller_ordentrabajo` DISABLE KEYS */;
INSERT INTO `taller_ordentrabajo` VALUES
(1,'OT-2026-001','Cambio de aceite y filtros según kilometraje de 60.000 km.',85000.00,'FINALIZADA','2026-12-17 18:03:53.852963',1,1),
(2,'OT-2026-002','Pastillas delanteras desgastadas al 80 %, discos con marca de rayado.',210000.50,'EN_REPARACION','2026-12-17 18:03:53.854738',2,3),
(3,'OT-2026-003','Revisión general de 30.000 km, cambio de aceite y bujías.',120000.00,'INGRESADA','2026-12-17 18:03:53.856382',1,4),
(4,'OT-2026-004','Ruido al frenar en eje trasero, revisar zapatas y tambores.',95000.00,'INGRESADA','2026-12-17 18:03:53.857944',2,2),
(5,'OT-2026-005','Cambio de filtro de aire y correa de accesorios, revisión de niveles.',145000.00,'FINALIZADA','2026-12-17 18:03:53.859557',1,3),
(6,'OT-2026-006','Reemplazo de líquido de frenos y revisión de cañerías y pinzas.',68000.00,'EN_REPARACION','2026-12-17 18:03:53.861037',2,1);
/*!40000 ALTER TABLE `taller_ordentrabajo` ENABLE KEYS */;
UNLOCK TABLES;
DROP TABLE IF EXISTS `taller_vehiculo`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `taller_vehiculo` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT,
  `patente` varchar(10) NOT NULL,
  `marca` varchar(50) NOT NULL,
  `modelo` varchar(50) NOT NULL,
  `anio` int(11) NOT NULL,
  `propietario_id` bigint(20) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `patente` (`patente`),
  KEY `taller_vehiculo_propietario_id_ee19cc76_fk_taller_cliente_id` (`propietario_id`),
  CONSTRAINT `taller_vehiculo_propietario_id_ee19cc76_fk_taller_cliente_id` FOREIGN KEY (`propietario_id`) REFERENCES `taller_cliente` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=5 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

LOCK TABLES `taller_vehiculo` WRITE;
/*!40000 ALTER TABLE `taller_vehiculo` DISABLE KEYS */;
INSERT INTO `taller_vehiculo` VALUES
(1,'BCDF12','Toyota','Hilux',2019,1),
(2,'JKLP45','Kia','Sportage',2021,1),
(3,'GHTR78','Hyundai','H-1',2018,2),
(4,'RZXW90','Nissan','Frontier',2023,3);
/*!40000 ALTER TABLE `taller_vehiculo` ENABLE KEYS */;
UNLOCK TABLES;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

