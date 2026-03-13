#ifndef __HASH_H__
#define __HASH_H__

#include "initialize.h"

void alloc_assert(void *p,char *s);



typedef struct buffer_info_Hash
{
	unsigned long read_hit;                      /*�����hit����ʾsector�����д�������û���еĴ���*/
	unsigned long read_miss_hit;  
	unsigned long write_hit;   
	unsigned long write_miss_hit;
	unsigned long write_free;   
	unsigned long eject;

	struct buffer_group *buffer_head;            /*as LRU head which is most recently used*/
	struct buffer_group *buffer_tail;            /*as LRU tail which is least recently used*/
	HASH_NODE	**nodeArray;     				 

	unsigned int max_buffer_sector;
	unsigned int buffer_sector_count;
    unsigned int additional_capacity;
    unsigned int parity_sector;

	unsigned int	count;		                 /*AVL����Ľڵ�����*/
	int 			(*keyCompare)(HASH_NODE * , HASH_NODE *);
	int			(*free)(HASH_NODE *);

    struct sub_request *temp_buffer_head;
    struct sub_request *temp_buffer_tail;
    unsigned int backup_capacity;
    unsigned int backup_sector_count;
    unsigned int extra_buffer;
	unsigned int write_sub_count;
	unsigned int unhit_sub_count;
	unsigned int pop_sector;
	unsigned int temp_store_sector;
	double arrive_fre;
	double window_unhit_ratio;
} tHash;


tHash *hash_create(int *freeFunc);
int hash_add(struct ssd_info *ssd,tHash *pHash ,  HASH_NODE *pInsertNode);
HASH_NODE *hash_find(struct ssd_info *ssd,tHash *pHash, HASH_NODE *pKeyNode,int raidID);
int hash_del(struct ssd_info *ssd,tHash *pHash ,HASH_NODE *pDelNode,int raidID);
void hash_node_free(tHash *pHash, HASH_NODE *pNode);
int hash_destroy(tHash *pHash);




















#endif