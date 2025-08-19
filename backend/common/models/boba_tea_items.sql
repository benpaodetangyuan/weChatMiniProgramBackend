DROP TABLE IF EXISTS `boba_tea`;
CREATE TABLE `boba_tea` (
  `id` varchar(255)  NOT NULL,
  `name` varchar(255)  PRIMARY KEY NOT NULL,
  `price` FLOAT  NOT NULL,
  `type` varchar(255)  NOT NULL,
  'image_url' varchar(255) NOT NULL
)CHARSET=utf8;
INSERT INTO `boba_tea` VALUES ()